from sqlalchemy import Column,Integer,String,Boolean,ForeignKey,Enum
from postgre_sql_based_api_notes.Task_mananger_app.SRC.utils.db import base

class Table_model(base):
    __tablename__="user_tasks"
    id=Column(Integer,primary_key=True)
    title=Column(String)
    description=Column(String ,default=" ")
    Status = Column(
    Enum("Private", "Public", name="task_status"),
    default="Private",
    nullable=False
)
    is_completed=Column(Boolean,default=False)
    user_id=Column(Integer,ForeignKey("User_table.id",ondelete="CASCADE"))