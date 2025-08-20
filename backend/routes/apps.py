from fastapi import APIRouter
from typing import List
from models.app_file import AppFile
from  database import SessionLocal
# from  db_init import  Sess
router = APIRouter()


@router.get("/", summary="获取应用列表")
def list_apps() -> List[dict]:
    """
    返回所有上传的应用信息
    """
    db = SessionLocal()
    try:
        apps = db.query(AppFile).all()
        # Only return a summary of each app
        result = []
        for app in apps:
            result.append({
                "id": app.id,
                "name": app.app_name,
                "bundle_id": app.bundle_id,
                "platform": app.platform,
                "version": app.version,
            })
        return result
    finally:
        db.close()

@router.get("/{app_id}", summary="获取单个应用详情")
def get_app(app_id: int):
    """
    根据 ID 查询应用信息
    """
    db = SessionLocal()
    try:
        app = db.query(AppFile).filter(AppFile.id == app_id).first()
        if app:
            return {
                "id": app.id,
                "name": app.app_name,
                "bundle_id": app.bundle_id,
                "platform": app.platform,
                "version": app.version,
                "file_path": app.file_path,
                "icon_path": app.icon_path,
                "description": app.description,
            }
        return {"error": "App not found"}
    finally:
        db.close()