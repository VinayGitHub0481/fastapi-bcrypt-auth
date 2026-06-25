
from passlib.context import CryptContext   #here to convert text password to bcrypt form we are using passlib
from server.validate import Validate_Input,Validate_password
from db.orm_model import User 
from sqlalchemy.orm import Session

pw_context=CryptContext(
    schemes=['bcrypt'],   #using bcrypt form and hashing the password 
    deprecated='auto'
)

#Hashing passwords 
def hash_password(password1:str):
    hashed=pw_context.hash(password1)
    print(hashed)
    return hashed 


#verify hashed passwords 
def verify_password(user_old_password:str,hashed_password:str):
     
   verify= pw_context.verify(user_old_password,hashed_password)

   if (verify==True):
        return "Valid user credentials"
   else:
        raise ValueError("Please check your password")




#here we are hashing the password and storing the hashed password in the db for security purpose 
def user_service(user:Validate_Input,db:Session):

    #here we are matching the fields coming from the user and setting it to the db fields to store

    data=user.model_dump()  #means json to dict form  

    new_user= User(
        name=data['name'],
        email=data['email'],
        age=data['age'],
        password=hash_password(data['password'])   #here the input password came and hashed and stores in db 
        )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"stored":"successfull"}


#get user by id
def get_by_id(user_id:int,db:Session):
       data= db.query(User).filter(User.id==user_id).first()

       return data 

#get all 
def get_all(db:Session):
     
    data= db.query(User).all()

    return data




#update by id and checking the password 
def user_update(id:int,user:Validate_password,db:Session):
     
     data=db.query(User).filter(User.id==id).first() #here based on the user id we are getting the instance Object 

     if not data:
          return "User not found with respective id"
     
     if not verify_password(user.old_password,data.password):   #here checking when user enters the password is it compatible with hashed one 
          
          raise ValueError("Invalid credentials")
     

     
     data.password=hash_password(user.new_password) #if old password matches then user can update with new password
     data.age=user.age  #from Validate_password field we get and update in the databse field age 

     
     db.commit()
     db.refresh(data)

     return {"message":"Fields updated Successfull"}




#delete user based on the id 

def delete_by_id_service(id:int,db:Session):
    user= db.query(User).filter(User.id==id).first()


    if not user:
         return "Din't found id to delete the data"
    
    db.delete(user)
    print(f"deleted record {user}")
    
    db.commit()
    
    return {"message":"deleted successfull"} 
     

     






















# mysql> select * from user;
# +----+-------+-------------------+------+--------------------------------------------------------------+
# | id | name  | email             | age  | password                                                     |
# +----+-------+-------------------+------+--------------------------------------------------------------+
# |  1 | navin | navin@example.com |   37 | $2b$12$wBEAvbW17k9O/9FGceP34e8k1DZznDeH8zDQZZS.MVa1X0GEpGXpu |
# |  2 | vin   | vin@example.com   |   24 | $2b$12$uONebErUlFizAEq82eQsT.uJlZrp21rdPRwVDPYmRMV9JV0rjGelW |
# +----+-------+-------------------+------+--------------------------------------------------------------+

#password:teluskovin id=1
#password:Simplevin  id=2



























