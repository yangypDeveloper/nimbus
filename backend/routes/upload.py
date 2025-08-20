from fastapi import APIRouter, UploadFile, File, Form
import os
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

# Import AppFile models
from models.app_file import AppFile

# Import parser functions

from utils.parser import parse_apk

router = APIRouter()

UPLOAD_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "..", "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)


# Setup SQLAlchemy session
DATABASE_URL = "sqlite:///../backend/db.sqlite3"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@router.post("/")
async def upload_file(
    file: UploadFile = File(...),
    description: str = Form(None),
):
    save_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(save_path, "wb") as f:
        f.write(await file.read())

    # Determine file type and parse
    ext = os.path.splitext(file.filename)[1].lower()
    if ext == ".apk":
        parsed = parse_apk(save_path,save_path)
    # elif ext == ".ipa":
        # parsed = parse_ipa(save_path)
    # elif ext == ".hap":
        # parsed = parse_hap(save_path)
    else:
        parsed = {
            "app_name": None,
            "bundle_id": None,
            "version": None,
            "platform": None,
        }

    db = SessionLocal()
    try:
        app_file = AppFile(
            app_name=parsed.get("app_name"),
            bundle_id=parsed.get("bundle_id"),
            version=parsed.get("version"),
            platform=parsed.get("platform"),
            file_path=save_path,
            description=description,
        )
        db.add(app_file)
        db.commit()
        db.refresh(app_file)
        file_info = {
            "id": app_file.id,
            "filename": file.filename,
            "file_path": save_path,
            "app_name": parsed.get("app_name"),
            "bundle_id": parsed.get("bundle_id"),
            "version": parsed.get("version"),
            "platform": parsed.get("platform"),
            "description": description,
            "status": "uploaded"
        }
    finally:
        db.close()
    return file_info