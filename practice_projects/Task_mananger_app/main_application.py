import uvicorn
from fastapi import FastAPI
from SRC.utils.db import base,enginue
from SRC.Tasks.router import task_router
from SRC.Users.router import user_routes
base.metadata.create_all(enginue)
task_app=FastAPI(title="Task mananger appliaction")
task_app.include_router(task_router)
task_app.include_router(user_routes)
uvicorn.run("main_application:task_app",host="127.0.0.1",port=8000)