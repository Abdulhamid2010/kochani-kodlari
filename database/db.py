import asyncpg
from config import config

class Database:
    def __init__(self):
        self.pool = None

    async def connection(self):
        self.pool = await asyncpg.create_pool(
            host=config["DB_HOST"],
            port=config["DB_PORT"],
            user=config["DB_USER"],
            password=config["DB_PASSWORD"],
            database=config["DB_NAME"],
        )
    async def add_user(self, telegram_id, name, surname, age, phone_number):
        ADMIN_ID = 6163218781
        role = "admin" if telegram_id == ADMIN_ID else "user"

        await self.pool.execute("""
            INSERT INTO users(telegram_id, name, surname, age, phone_number, role)
            VALUES($1, $2, $3, $4, $5, $6)
        """, telegram_id, name, surname, age, phone_number, role)

    async def is_user_exists(self, telegram_id):
        return await self.pool.fetchval(
            "SELECT EXISTS (SELECT 1 FROM users WHERE telegram_id=$1)", telegram_id
        )

    async def profile(self, tg_id):
        row = await self.pool.fetchrow("""
            SELECT name, surname, age, phone_number, role 
            FROM users WHERE telegram_id=$1
        """, tg_id)
        return dict(row) if row else None

    async def get_user_role(self, telegram_id):
        return await self.pool.fetchval(
            "SELECT role FROM users WHERE telegram_id=$1", telegram_id
        )

    async def get_users(self):
        rows = await self.pool.fetch("""
            SELECT id, telegram_id, name, surname, role 
            FROM users ORDER BY id
        """)
        return [dict(row) for row in rows]

    async def update_role(self, user_id, role):
        await self.pool.execute(
            "UPDATE users SET role=$1 WHERE id=$2", role, user_id
        )
    async def get_products(self):
        rows = await self.pool.fetch("SELECT id, name, price FROM products ORDER BY id")
        return [dict(row) for row in rows]

    async def get_product(self, product_id):
        row = await self.pool.fetchrow(
            "SELECT id, name, price, description FROM products WHERE id=$1",
            product_id
        )
        return dict(row) if row else None

    async def add_product(self, name, price, description):
        await self.pool.execute("""
            INSERT INTO products(name, price, description)
            VALUES($1,$2,$3)
        """, name, price, description)

    async def delete_product(self, product_id):
        await self.pool.execute(
            "DELETE FROM products WHERE id=$1", product_id
        )

    async def update_product(self, product_id, name, price, description):
        await self.pool.execute("""
            UPDATE products 
            SET name=$1, price=$2, description=$3 
            WHERE id=$4
        """, name, price, description, product_id)

  
    async def add_to_cart(self, user_id, product_id):
        await self.pool.execute("""
            INSERT INTO cart(user_id, product_id) 
            VALUES($1,$2)
        """, user_id, product_id)

    async def get_cart(self, user_id):
        rows = await self.pool.fetch("""
            SELECT p.id, p.name, p.price
            FROM cart c
            JOIN products p ON p.id = c.product_id
            WHERE c.user_id=$1
        """, user_id)
        return [dict(row) for row in rows]

    async def clear_cart(self, user_id):
        await self.pool.execute(
            "DELETE FROM cart WHERE user_id=$1", user_id
        )

    async def create_order(self, user_id, total, products):
        order_id = await self.pool.fetchval("""
            INSERT INTO orders(user_id, total, status)
            VALUES($1,$2,'pending')
            RETURNING id
        """, user_id, total)

        for p in products:
            await self.pool.execute("""
                INSERT INTO order_items(order_id, product_id)
                VALUES($1,$2)
            """, order_id, p["id"])

        await self.clear_cart(user_id)

    async def get_user_orders(self, user_id):
        rows = await self.pool.fetch("""
            SELECT 
                o.id AS order_id,
                o.total,
                o.status,
                o.created_at,
                COALESCE(
                    json_agg(
                        json_build_object(
                            'id', p.id,
                            'name', p.name,
                            'price', p.price
                        )
                    ) FILTER (WHERE p.id IS NOT NULL),
                    '[]'
                ) AS products
            FROM orders o
            LEFT JOIN order_items oi ON o.id = oi.order_id
            LEFT JOIN products p ON oi.product_id = p.id
            WHERE o.user_id = $1
            GROUP BY o.id
            ORDER BY o.id DESC
        """, user_id)

        return [
            {
                "order_id": row["order_id"],
                "total": row["total"],
                "status": row["status"],
                "created_at": row["created_at"],
                "products": row["products"]
            }
            for row in rows
        ]

    async def get_all_orders(self):
        rows = await self.pool.fetch("""
            SELECT 
                o.id AS order_id,
                o.total,
                o.status,
                o.created_at
            FROM orders o
            ORDER BY o.id DESC
        """)
        return [dict(row) for row in rows]

    async def update_order_status(self, order_id, status):
        await self.pool.execute(
            "UPDATE orders SET status=$1 WHERE id=$2",
            status, order_id
        )