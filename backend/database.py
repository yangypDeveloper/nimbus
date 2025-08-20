from sqlalchemy.orm import sessionmaker
from db_init import engine

# 每次数据库操作都用 SessionLocal() 创建一个新的 session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)