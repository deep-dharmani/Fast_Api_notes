from postgre_sql_based_api_notes.Task_mananger_app.SRC.Tasks.dtos import Taskschema
from sqlalchemy.orm import Session
from postgre_sql_based_api_notes.Task_mananger_app.SRC.Tasks.models import Table_model
from fastapi import HTTPException
from postgre_sql_based_api_notes.Task_mananger_app.SRC.Users.models import usermodel
def create_task(body:Taskschema,db:Session,user:usermodel):
    data=body.model_dump()
    new_task=Table_model(title=data["title"],\
description=data["description"],Status=data["Status"],is_completed=data["is_completed"],user_id=user.id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return {"msg":"Task created successfully","data":new_task}
def get_tasks(db:Session,user:usermodel,user_id:str):
    tasks_private:Table_model=db.query(Table_model).filter(Table_model.Status=="Private",Table_model.user_id==user.id).all()
    tasks_public:Table_model=db.query(Table_model).filter(Table_model.Status=="Public" , Table_model.user_id==user_id).all()
    if user.id != user_id and not tasks_public  :
        return {"msg":"This user has no any public task"}
    if user.id != user_id:
        return {"All_public_tasks":tasks_public}
    return {"msg":"Your all tasks","private":tasks_private,"public":tasks_public}

def get_one_task(id:int,db:Session,user:usermodel):
    one_task:Table_model=db.query(Table_model).get(id)
    if not one_task:
        raise HTTPException(404,detail="Id not found")
    if one_task.user_id != user.id:
        if one_task.Status=="Public":
            return {"status":"fetched successfully","data":one_task}
        raise HTTPException(403,detail="you have not access to see that task")
    return {"status":"fetched successfully","data":one_task}

def update_task(body:Taskschema,id:int,db:Session,user:usermodel):
    one_task=db.query(Table_model).get(id)
    if not one_task:
        raise HTTPException(404,detail="Id not found")
    if one_task.user_id != user.id:
        raise HTTPException(403,detail="you have not access to update that task")
    one_task.title=body.title
    one_task.description=body.description
    one_task.is_completed=body.is_completed
    one_task.Status==body.Status
    db.commit()
    db.refresh(one_task)
    return {"msg": "succesfully updated"}

def delete_stuedent(id:int,db:Session,user:usermodel):
    one_stuedent=db.query(Table_model).filter(Table_model.id==id).first()
    if not one_stuedent:
        raise HTTPException(404,detail="Not founded with this id")
    if one_stuedent.user_id != user.id:
            raise HTTPException(403,detail="you have not access to update that task")
    db.delete(one_stuedent)
    db.commit()
    return None