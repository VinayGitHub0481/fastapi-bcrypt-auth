
from fastapi import FastAPI,HTTPException,Depends
from db.db_setup import get_data,base,engine
from db.orm_model import User
from server.validate import Validate_Input,Validate_password
from server.service import user_service,get_by_id,get_all,user_update,delete_by_id_service
from sqlalchemy.orm import Session



app=FastAPI()

base.metadata.create_all(bind=engine)


@app.post("/user")
def user_details(user:Validate_Input,db:Session=Depends(get_data)): #here the session will be depend on session Object 
    #if the user details are invalid then the pydantic model will give respective errors 
    
    return user_service(user,db)


@app.get("/user/{user_id}")   #as path paramter
def get_user_by_id(user_id:int,db:Session=Depends(get_data)):
   
   return get_by_id(user_id,db)



@app.get("/all")
def get_all_users(db:Session=Depends(get_data)):

    return get_all(db)
    


@app.put("/update")
def update_by_id(user_id:int,password:Validate_password,db:Session=Depends(get_data)):

    return user_update(user_id,password,db)


@app.delete("/id")
def delete_by_id(user_id:int,db:Session=Depends(get_data)):

    return delete_by_id_service(user_id,db)
















































