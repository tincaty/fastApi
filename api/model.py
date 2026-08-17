from sqlmodel import SQLModel ,Field
from typing import Optional

#defines user structure 

class User(SQLModel ,table=True):
    id:int|None=Field(default=None ,primary_key=True)
    username:Optional[str]=None
    password:Optional[str]=None



# defines product model
class Product(SQLModel ,table=True):
     id:int|None=Field(default=None ,primary_key=True)
     price:Optional[float]
     description:Optional[str]
     quantity:Optional[str]

