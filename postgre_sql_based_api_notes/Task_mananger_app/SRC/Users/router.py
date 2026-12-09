from fastapi import APIRouter,Depends,status,Request,BackgroundTasks
from postgre_sql_based_api_notes.Task_mananger_app.SRC.Users import controllers
from sqlalchemy.orm import Session
from postgre_sql_based_api_notes.Task_mananger_app.SRC.Users.dtos import userschema,loginschema
from postgre_sql_based_api_notes.Task_mananger_app.SRC.utils.db import get_db
from postgre_sql_based_api_notes.Task_mananger_app.SRC.Users import dtos

user_routes=APIRouter(prefix="/user")

@user_routes.post("/register",status_code=status.HTTP_201_CREATED)
async def register(body:userschema,bg_task:BackgroundTasks,db:Session=Depends(get_db)):
    return await controllers.register(body,db,bg_task)

@user_routes.post("/login",status_code=status.HTTP_200_OK)
def login(body:loginschema,db:Session=Depends(get_db)):
    return controllers.login_user(body,db)

@user_routes.get("/is_auth",status_code=status.HTTP_200_OK,response_model=dtos.tokenmodel)
def auth(request:Request,db:Session=Depends(get_db)):
    return controllers.authenticate(request,db)