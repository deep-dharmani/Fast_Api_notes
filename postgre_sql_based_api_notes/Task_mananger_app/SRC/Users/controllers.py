from postgre_sql_based_api_notes.Task_mananger_app.SRC.Users.dtos import userschema,loginschema 
from sqlalchemy.orm import Session
from postgre_sql_based_api_notes.Task_mananger_app.SRC.Users.models import usermodel
from fastapi import HTTPException,Request,Header,BackgroundTasks
from pwdlib import PasswordHash
import jwt
from jwt.exceptions import InvalidTokenError
from postgre_sql_based_api_notes.Task_mananger_app.SRC.utils.settings import final_setting
from datetime import datetime,timedelta
from postgre_sql_based_api_notes.Task_mananger_app.SRC.utils.mail import simple_send
password_hash=PasswordHash.recommended()

def get_hash_password(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)



async def register(body:userschema,db:Session,bg_task:BackgroundTasks):
    is_user=db.query(usermodel).filter(usermodel.username==body.username).first()
    if is_user:
        raise HTTPException(400,"Unavailable username")
    is_email=db.query(usermodel).filter(usermodel.email==body.email).first()
    if is_email:
        raise HTTPException(400,f"please add another email allready account is present with {is_email.username}")
    hash_password=get_hash_password(body.password)
    new_user=usermodel(
    name=body.name,
    username=body.username,
    hash_password=hash_password,
    email=body.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    bg_task.add_task(simple_send,[new_user.email])
    return {"finally":f"sucessfully signed in...with username:{body.username} and password:{body.password}"}

def login_user(body:loginschema,db:Session):
    user=db.query(usermodel).filter(usermodel.username==body.username).first()
    if not user:
        raise HTTPException(401,"Invalid user")
    if not verify_password(body.password,user.hash_password):
        raise HTTPException(401,f"Incorrect password for {body.username}")

    exp_time=datetime.now()+timedelta(hours=final_setting.EXP_TIME)
    token=jwt.encode({"_id":user.id,"exp":exp_time.timestamp()},final_setting.SECRET_KEY,final_setting.ALGORITHM)
    return {"token":token}

def authenticate(request:Request,db:Session):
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
    except  InvalidTokenError:
        raise HTTPException(401,detail="You entered invalid token or your token is expired")