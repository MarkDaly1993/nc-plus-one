from pydantic import BaseModel

#Moduel is used to store the BaseModel class used in endpoints

class User_Login(BaseModel):
    email: str 
    password: str

class User_Create(BaseModel):
    name: str
    email: str
    password: str