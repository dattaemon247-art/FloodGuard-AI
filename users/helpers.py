from fastapi import Request, HTTPException, status, Depends
import jwt
from utills.settings import settings
from users.models import UserModel
from jwt.exceptions import InvalidTokenError
from utills.db import get_db
from sqlalchemy.orm import Session






def is_authenticated(request : Request,db : Session = Depends(get_db)):
    try:
            token = request.headers.get('authorization')
        
            if not token:
                raise HTTPException(status_code= status.HTTP_401_UNAUTHORIZED, detail= " You are unauthorized")
            token = token.split(" ")[-1]
        
            data = jwt.decode(token, settings.SECRET_KEY, [settings.ALGORITHM])
        
            user_id = data.get('_id')
            exp_time = data.get('exp')
        
        
            user = db.query(UserModel).filter(UserModel.id == user_id).first()
        
            if not user : 
                raise HTTPException(status_code= status.HTTP_401_UNAUTHORIZED, detail= " You are unauthorized")
        
            return user

    except InvalidTokenError:
        raise HTTPException(status_code= status.HTTP_401_UNAUTHORIZED, detail= " You are unauthorized")

