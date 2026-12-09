from pydantic import BaseModel
from typing import Literal
class Taskschema(BaseModel):
    title: str
    description: str=" "
    Status:Literal["Private","Public"]
    is_completed: bool=False
    user_id:int|None=0