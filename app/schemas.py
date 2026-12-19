from pydantic import BaseModel,EmailStr
from datetime import datetime
from typing import Optional

class PostBase(BaseModel):
    title: str
    content:str
    published:bool

class PostCreate(PostBase):
    pass


class UserOut(BaseModel):
    id : int
    email : EmailStr
    created_at : datetime

    class config:
        orm_mode = True


class Post(PostBase):
    id:int
    owner_id:int
    created_at:datetime
    owner:UserOut
    

    class config:
        orm_mode = True

class Usercreate(BaseModel):
    email:EmailStr
    password : str
    

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class token(BaseModel):
    access_token:str
    token_type:str

class tokendata(BaseModel):
    id : Optional[int] = None