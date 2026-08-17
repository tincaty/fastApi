from fastapi import FastAPI ,Depends
from sqlmodel import Session
from db import init_database ,create_session
from model import User ,Product
import traceback

#create a server instance 
app = FastAPI(title="Simple Python Api with database connection configuration Enjoy")

# init database 
@app.on_event("startup")
def database_init():
    init_database()
    
@app.get("/")
def testConnection(sesion:Session=Depends(create_session)):
    return"Database connected successfully"
   
    
@app.post("/create user")
def create_user(user:User,session:Session=Depends(create_session)):
    try:
        #gets data from the frontend 
        #checks if password is less than 6 characters 
        if(user.password.__len__() < 6):
            return "Please enter more strong password,Enjoy"
        session.add(User(username=user.username ,password=user.password))
        session.commit()
        return "User created successfully"
    
    
    except Exception  as e:
        print(f"There is errors occurs during creation user: {e}")
        traceback.print_exc()
        raise # uongo uo
        


@app.post("/create/product")
def create_product(product:Product ,session:Session=Depends(create_session)):
    try:
        session.add(product)
        session.commit()
        return "Product created successfully"
    except Exception as e:
        print(f"There is error occurs during creating product: {e}")
        traceback.print_exc()
        raise
    



@app.patch("/update/user/{id}")
def update_user(id:int,user:User,session:Session=Depends(create_session)):
    try:  
        present_user=session.get(User,id)
        if not present_user: 
            return "User not found"
            
        present_user.username=user.username
        present_user.password=user.password
        session.commit()
        return present_user    
         
    except Exception as e:
        print(f"There is error occurs during creating product: {e}")
        traceback.print_exc()
        raise    
    
    
    


@app.patch("/update/product/{id}")
def update_product(id:int,product:Product ,session:Session=Depends(create_session)):
   try:
        #cheching if id is present
           if(not product.id ):
               return "Id is required"
           #checking if product present by fetching form database 
           present_product=session.get(Product ,id)
           if(not present_product):
               return f"Product with {id} not found"
           present_product.description=product.description
           present_product.price=product.price
           present_product.quantity=product.quantity
           session.commit()
           return "Product updated successfully Enjoy"
   except Exception as e:
       print(f"There is errors occurs during product update: {e}")  
       traceback.print_exc()
       raise 
    




# api for getting  product based on the id 
@app.get("/product/{id}")
def fetch_product(id:int ,product:Product,session:Session=Depends(create_session)):
    try:
        #checking if id present 
        if(not id):
            return "Id not present"
        #fetch the product 
        present_product=session.get(Product,id)
        if(not present_product):
            return "Product not found"
        return present_product
    except  Exception as e:
        print(f"There is errors occurs during finding product by id {e}")
        traceback.print_exc()
        raise