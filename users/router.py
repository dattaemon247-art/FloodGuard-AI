from fastapi import APIRouter,Depends, status, HTTPException, Depends, Request
from sqlalchemy.orm import Session
from users.dtos import UserSchema, UserResponseSchema, LoginSchema
from utills.db import get_db
from users import controller

user_route = APIRouter(prefix='/user')

@user_route.post('/register',response_model=UserResponseSchema, status_code= status.HTTP_201_CREATED)
def register(body : UserSchema, db : Session = Depends(get_db)):
    return controller.register(body, db)




@user_route.post('/login',status_code= status.HTTP_200_OK)
def login(body : LoginSchema, db : Session = Depends(get_db)):
    return controller.login(body,db)



@user_route.get('/is_auth', response_model= UserResponseSchema,status_code= status.HTTP_200_OK)
def is_authenticated(request : Request, db : Session = Depends(get_db)):
    return controller.is_authenticated(request, db)