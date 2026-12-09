from fastapi import APIRouter,Depends,status
from postgre_sql_based_api_notes.Task_mananger_app.SRC.Tasks  import controllers
from postgre_sql_based_api_notes.Task_mananger_app.SRC.Tasks.dtos import Taskschema
from postgre_sql_based_api_notes.Task_mananger_app.SRC.utils.db import get_db
from sqlalchemy.orm import Session
from postgre_sql_based_api_notes.Task_mananger_app.SRC.Users.models import usermodel 
from postgre_sql_based_api_notes.Task_mananger_app.SRC.utils.helpers import authenticate
task_router=APIRouter(prefix="/tasks")
@task_router.post("/create",status_code=status.HTTP_201_CREATED)
def create(body:Taskschema,db = Depends(get_db),user:usermodel=Depends(authenticate)):
    return controllers.create_task(body,db,user)

@task_router.get("/all_task/{user_id}",status_code=status.HTTP_200_OK)
def all_task(user_id:int,db = Depends(get_db),user:usermodel=Depends(authenticate)):
    return controllers.get_tasks(db,user,user_id)

@task_router.get("/all_task/{task_id}",status_code=status.HTTP_200_OK)
def specific_task(task_id:int,db=Depends(get_db),user:usermodel=Depends(authenticate)):
    return controllers.get_one_task(task_id,db,user)

@task_router.put("/Update_task/{id}",status_code=status.HTTP_201_CREATED)
def Update_task(body:Taskschema,id:int,db=Depends(get_db),user:usermodel=Depends(authenticate)):
    return controllers.update_task(body,id,db,user)

@task_router.delete("/delete_task/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_stuedent(id:int,db:Session=Depends(get_db),user:usermodel=Depends(authenticate)):
    return controllers.delete_stuedent(id,db,user)