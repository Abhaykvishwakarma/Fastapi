from fastapi import FastAPI,Response,status,HTTPException,Depends
from fastapi.params import Body


from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor

from . import models,schemas,utils
from .database import get_db, engine
from .routers import post,user,auth

models.Base.metadata.create_all(bind=engine)

app = FastAPI()



    
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

# try:
#     conn = psycopg2.connect(host='localhost',database='fastapi_new_jrny',user='postgres',password='abhay2524',cursor_factory=RealDictCursor)
#     cursor = conn.cursor()
#     print("database connection successfull!")

# except Exception as error:
#     print("connection to the database failed")
#     print("error",error)

my_post = [{"title":"welcome to india","content":"In india you will have lot's of fun","id":1},{"title":"story of a 20 years old boy","content":"here you will know about a man","id":2}]

def find_post(id):
    for p in my_post:
        if p["id"] == id:
            return p

def get_index(id):
    for i,n in enumerate(my_post):
        if n["id"] == id:
            return i

@app.get("/")
def root():
    return {"message" : "Hello world"
    "This is me you abhay and i will grow and build my great future and i know that i can i will become the person i want and earn the money what i want"}




