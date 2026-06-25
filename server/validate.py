

from pydantic import BaseModel,Field,field_validator,model_validator,EmailStr
from typing import Annotated

Age=Annotated[int,Field(...,ge=18,le=60)]


class Validate_Input(BaseModel):

    name:str=Field(...,min_length=3,max_length=40)
    email:EmailStr=Field(...,description="Enter a valid mail id")
    age:Age 
    password:str=Field(...,min_length=8,max_length=20,description="Enter the password uniquely")
    confirm_password:str=Field(...,min_length=8,max_length=20,description="The password must match")


    @field_validator("name")
    @classmethod
    def validate_name(cls,data):

        if any (char.isdigit() for char in data):
            raise ValueError("name must consist of characters")
        
        return data 
    
    
    @model_validator(mode="after")
    def validate_password(self):
        if self.password != self.confirm_password :
            raise ValueError("Credentials mismatch")
        
        return self
    



#another model for validating passwords 

class Validate_password(BaseModel):
    old_password:str 
    new_password:str=Field(...,min_length=8,max_length=30)
    age:Age









































