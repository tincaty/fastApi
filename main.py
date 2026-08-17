# let starts programming  and using fast API

from fastapi import FastAPI



# create fastapi object 
app=FastAPI()

# create a simple get method 
@app.get("/")
def home():
    return {"Welcome to my fastapi"}
