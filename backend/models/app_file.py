from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class AppFile(Base):
    __tablename__ = "apps"
    id = Column(Integer, primary_key=True, index=True)
    app_name = Column(String(100))
    bundle_id = Column(String(100))
    version = Column(String(20))
    platform = Column(String(10))
    file_path = Column(Text)
    icon_path = Column(Text, nullable=True)
    description = Column(Text, nullable=True)