import uvicorn
from fastapi import FastAPI
from postgre_sql_based_api_notes.Task_mananger_app.SRC.utils.db import base,enginue
from postgre_sql_based_api_notes.Task_mananger_app.SRC.Tasks.router import task_router
from postgre_sql_based_api_notes.Task_mananger_app.SRC.Users.router import user_routes
base.metadata.create_all(enginue)
task_app=FastAPI(title="Task mananger appliaction")
task_app.include_router(task_router)
task_app.include_router(user_routes)
uvicorn.run("main_application:task_app",host="127.0.0.1",port=8000)