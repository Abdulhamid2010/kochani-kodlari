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
    async def add_user(self,telegram_id,name,surename,age,phone_number):
        query="""
        insert into users(telegram_id,name,surename,age,phone_number) values($1,$2,$3,$4,$5);
        """
        await self.pool.execute(query,telegram_id,name,surename,age,phone_number)
    async def is_user_exists(self, telegram_id: int) -> bool:
        query = """
        SELECT EXISTS (
        SELECT 1 FROM users WHERE telegram_id = $1
        );
        """
        return await self.pool.fetchval(query, telegram_id)
    async def profile(self,tg_id):
        query="""
        select name,surename,age,phone_number,role from users where telegram_id=$1;
        """
        return await self.pool.fetchrow(query,tg_id)
    
    async def get_user_role(self, telegram_id):
        query = """SELECT role FROM users WHERE telegram_id=$1"""
        return await self.pool.fetchval(query, telegram_id)
    async def get_users(self):
        query="""
        select name,surename,role,id from users order by id;
        """
        return await self.pool.fetch(query)
    async def update_role(self,user_id,role):
        query="""
        update users set role=$1 where id=$2;
        """
        await self.pool.execute(query,role,user_id)
    async def get_products(self):
        query="""
        select id,name,price from products order by id;
        """
        return await self.pool.fetch(query)
    
    async def add_product(self,name,price,description):
        query="""
        insert into products(name,price,description) values($1,$2,$3);
        """
        await self.pool.execute(query,name,price,description)
    
    async def delete_product(self,product_id):
        query="""
        delete from products where id=$1;
        """
        await self.pool.execute(query,product_id)
    
    async def update_product(self,product_id,name,price,description):
        query="""
        update products set name=$1,price=$2,description=$3 where id=$4;
        """
        await self.pool.execute(query,name,price,description,product_id)