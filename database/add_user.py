async def add_user(self, telegram_id, name, surname, age, phone_number):
    ADMIN_ID =  6163218781
    if telegram_id == ADMIN_ID:
        role = "admin"
    else:
        role = "user"

    query = """
    INSERT INTO users(telegram_id, name, surname, age, phone_number, role)
    VALUES($1, $2, $3, $4, $5, $6);
    """

    await self.pool.execute(
        query,
        telegram_id,
        name,
        surname,
        age,
        phone_number,
        role
    )