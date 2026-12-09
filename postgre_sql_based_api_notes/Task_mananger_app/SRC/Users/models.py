from sqlalchemy import Column,String,Integer,DateTime,Boolean
from postgre_sql_based_api_notes.Task_mananger_app.SRC.utils.db import base

class usermodel(base):
    __tablename__="User_table"

    id=Column(Integer,primary_key=True,autoincrement=True)
    name=Column(String)
    username=Column(String,nullable=False)
    hash_password=Column(String,nullable=False)
    email=Column(String)
