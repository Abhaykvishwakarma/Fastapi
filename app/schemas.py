from pydantic import BaseModel,EmailStr
from datetime import datetime
from typing import Optional

class PostBase(BaseModel):
    title: str
    content:str
    published:bool=True

class PostCreate(PostBase):
    pass

class Post(BaseModel):
    id:int
    title:str
    content:str
    published:bool
    created_at:datetime

    class config:
        orm_mode = True

class Usercreate(BaseModel):
    email:EmailStr
    password : str
    

class UserOut(BaseModel):
    id : int
    email : EmailStr
    created_at : datetime

    class config:
        orm_mode = True

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class token(BaseModel):
    access_token:str
    token_type:str

class tokendata(BaseModel):
    id : Optional[int] = None