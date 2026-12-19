from fastapi import FastAPI
from . import models
from .database import engine
from .routers import post,user,auth

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
    
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message" : "Hello world"
    "This is me you abhay and i will grow and build my great future and i know that i can i will become the person i want and earn the money what i want"}




