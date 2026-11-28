from sqlalchemy import Column,Integer,String , Float, ForeignKey
from utills.db import Base

class Prediction(Base):
    __tablename__ = "predictions"
    id = Column(Integer, primary_key= True,index= True)
    location = Column(String, nullable= False)
    rainfall = Column(Float, nullable= False)
    humidity = Column(Float, nullable= False)
    river_water_level = Column(Float, nullable= False)

    user_id = Column(Integer, ForeignKey('users.id', ondelete= "CASCADE"))