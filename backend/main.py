from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# 路由
from routes import upload, apps

# 创建应用
app = FastAPI(
    title="Nimbus 内网分发系统",
    description="一个轻量级内部分发平台，支持 iOS / Android / 鸿蒙",
    version="0.1.0",
)

# 跨域支持（前后端分离时需要）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 内网可放开，也可限制为 ["http://192.168.1.xxx"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(upload.router, prefix="/upload", tags=["Upload"])
app.include_router(apps.router, prefix="/apps", tags=["Apps"])


@app.get("/")
def root():
    return {"message": "Welcome to Nimbus 内网分发系统 🚀"}


if __name__ == "__main__":
    # 启动服务
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)