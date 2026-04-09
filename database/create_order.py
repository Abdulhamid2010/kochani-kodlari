async def create_order(self, user_id, total, items):
    query = """
    INSERT INTO orders(user_id, total)
    VALUES($1, $2) RETURNING id;
    """
    order_id = await self.pool.fetchval(query, user_id, total)

    for item in items:
        await self.pool.execute(
            "INSERT INTO order_items(order_id, product_id) VALUES($1,$2)",
            order_id,
            item["id"]
        )