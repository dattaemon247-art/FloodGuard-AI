from sqlalchemy import text
from utills.db import engine

with engine.connect() as connection:

    database = connection.execute(
        text("SELECT current_database()")
    ).scalar()

    user = connection.execute(
        text("SELECT current_user")
    ).scalar()

    print("Database:", database)
    print("User:", user)