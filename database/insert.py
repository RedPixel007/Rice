from database.DBcm import DBContextManager
from flask import current_app

def insert_sql(sql, params):
    with DBContextManager(current_app.config["db_config"]) as cursor:
        if cursor is None:
            raise ValueError("Курсор не создан")
        print(params)
        cursor.execute(sql, params)

        if cursor.description:
            return cursor.fetchone()
        return None