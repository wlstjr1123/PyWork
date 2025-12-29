from A00b_Database import Database
import os
from dotenv import load_dotenv

load_dotenv('.env')

conn_info = {
    'host': os.getenv('db_host'),
    'user': os.getenv('db_user'),
    'password': os.getenv('db_password'),
    'database': os.getenv('db_database'),
}

try: 
    db = Database()
    db.connect(**conn_info)
    db.create_table()

    db.execute("INSERT INTO users(password, created_at) VALUES('pw888', '2023-01-01 23:19:04')")

    print(db.select_one("SELECT * FROM users ORDER BY uid DESC"))

    print()

    print(db.select_all("SELECT * FROM users ORDER BY uid DESC"))
finally:
    if db: db.close()