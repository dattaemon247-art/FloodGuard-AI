from utills.db import Base, engine

from app.models.predictions import Prediction

Base.metadata.create_all(bind = engine)

print("Table Created Successfully")

