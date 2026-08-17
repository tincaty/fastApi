
#let create user model 
"""  
SQLMODEL - This is the most common used ORM for python and it support all databases

Create a Table with SQLModel - Use the Engine

Here's a reminder of the table structure we want:
id	name	secret_name	        age
1	Deadpond	Dive Wilson 	    null
2	Spider-Boy	Pedro Parqueador	null
3	Rusty-Man	Tommy Sharp	        48

Note None- repesent null on the database schema 


"""
from sqlmodel import Field ,SQLModel
from typing import Optional
class User(SQLModel , table=True):
    id:int | None= Field(default=None ,primary_key=True)
    name:str
    username:str
    age:int | None=None
    
    
    
    
