


from fastapi import FastAPI , Depends
from utils.db import *
from sqlalchemy.orm import Session
from blog.dtos import*
from utils.auth import *

server = FastAPI()


Base.metadata.create_all(engine)

@server.get("/")
def hello():
    return "welcome"


@server.post("/register")
def newUser(body:UserSchema,db:Session=Depends(get_db)):
    return register(body,db)

@server.post("/login")
def login_user(body:LoginSchema,db:Session=Depends(get_db)):
    return login(body, db)