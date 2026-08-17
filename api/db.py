from sqlmodel import SQLModel ,Session ,create_engine
import traceback

url_database=""
engine=create_engine(url_database,echo=True)

# defines function  for init database 
def init_database():
    try:
        SQLModel.metadata.create_all(engine)
      
    except Exception as e:
        print(f"There is eeror occurs during database initilization ,{e}")
        traceback.print_exc()
        raise



#prepare the sesiion for database operations
def create_session():
    try:   
        with Session(engine) as session:
            yield session
    except Exception as e:
        print(f"There is error occurs during creating database section,{e}")
        traceback.print_exc()
        raise
        