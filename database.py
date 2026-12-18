from typing import Optional
from datetime import datetime, timezone
from sqlmodel import Field, SQLModel, create_engine, Session

sqlite_url = "sqlite:///./app_database.db"
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})


# ตารางสารพัดประโยชน์ เก็บข้อมูลได้ทุกรูปแบบโดยไม่ต้องแก้โครงสร้างตาราง
class AppRecord(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    collection: str = Field(default="items", index=True)  # แยกประเภทข้อมูล เช่น feed, profile
    data_json: str  # เก็บข้อมูลทั้งหมดในรูปแบบ JSON
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session