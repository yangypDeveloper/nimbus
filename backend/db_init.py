# backend/db_init.py

import os
from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.orm import declarative_base
from models.app_file import AppFile
# 数据库路径
DB_PATH = os.path.join(os.path.dirname(__file__), "db.sqlite3")
engine = create_engine(f"sqlite:///{DB_PATH}", echo=True)  # echo=True 打印 SQL

Base = declarative_base()



# 创建表
if __name__ == "__main__":
    Base.metadata.create_all(engine)
    print("SQLite 数据库和表已创建:", DB_PATH)