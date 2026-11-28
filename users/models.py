from sqlalchemy import Column, String, Integer, DATETIME, Boolean
from pydantic import EmailStr
from utills.db import Base

class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key= True)
    name = Column(String)
    username = Column(String, nullable= False)
    hash_password = Column(String, nullable= False)
    email = Column(String)




