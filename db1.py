from sqlmodel import SQLModel ,create_engine , Session
from model1 import User


db_url="mysql+pymysql://root:tonombe@localhost:3306/fastapi"

# create engine 

engine=create_engine(db_url,echo=True)

"""  What is this engine 
it is object which handles commincation on the database server it take url as arqument.

"""
def  create_database_and_tables():
     SQLModel.metadata.create_all(engine)

"""
SQLModel MetaData
Whenever you create a SQLModel class and pass table to True it automatically 
have attribute metadata from Metadata class.

A Metadata instance has the method called create_all() which take engine as argument.
This is used to create database and all tables registered on Metadata object.

"""


def  insert_data():
    user1=User(name="thomas" ,username="tonombe",age=34)
    user2=User(name="liam" ,username="ibu",age=11)
    user3=User(name="catherine" ,username="cath",age=20)
    user4=User(name="juliana" ,username="mama",age=52)
    #creat session
    with Session(engine) as session:
        
       session.add(user1)
       session.add(user2)
       session.add(user3)
       session.add(user4)
       session.commit()
    
"""
Create a Session
Engine is the single object that uses across the whole application 
that connective our application with database servers.

But session represents a single/group of opeartion for
specific request/opeartion/action on the database.
"""

def main():
    create_database_and_tables()
    insert_data()
    

if __name__== "__main__":
    main()