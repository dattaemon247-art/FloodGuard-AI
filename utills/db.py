from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from utills.settings import settings

Base = declarative_base()

engine = create_engine(url= settings.DB_CONNECTION, echo= True)

LocalSession = sessionmaker(bind= engine, autocommit = False, autoflush= False)


def get_db():
    session = LocalSession()
    try : 
        yield session
    finally:
        session.close()