from fastapi import Request,HTTPException,Depends
from sqlalchemy.orm import Session
from jwt.exceptions import InvalidTokenError
import jwt
from postgre_sql_based_api_notes.Task_mananger_app.SRC.Users.models import usermodel
from postgre_sql_based_api_notes.Task_mananger_app.SRC.utils.settings import final_setting
from postgre_sql_based_api_notes.Task_mananger_app.SRC.utils.db import get_db
def authenticate(request:Request,db:Session=Depends(get_db)):
    try:
        key="authentication"
        token=request.headers.get(key)
        if not token:
            raise HTTPException(401,detail=f"No any token is passed with key:{key}")
        token=token.split(" ")[-1]
        data=jwt.decode(token,final_setting.SECRET_KEY,final_setting.ALGORITHM)
        user_id=data.get("_id") 
        user=db.query(usermodel).filter(usermodel.id==user_id).first()
        return user
    except InvalidTokenError:
        raise HTTPException(401,detail="You entered invalid token or your token is expired")

