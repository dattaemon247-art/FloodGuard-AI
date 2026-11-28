from fastapi import APIRouter,HTTPException,status, Depends
from app.schemas.predictions import PredictionUpdate, PredictionCreate ,PredictionResponse
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.predictions  import Prediction
from utills.db import get_db
from users.helpers import is_authenticated
from app.services import prediction_services
from users.models import UserModel

router = APIRouter(prefix= '/predictions',tags= ['Predictions'])



@router.post('/',response_model= PredictionResponse, status_code= status.HTTP_201_CREATED)

def create_prediction(data : PredictionCreate, 
                      db : Session = Depends(get_db), user : UserModel = Depends(is_authenticated)):

    new_prediction = Prediction(
        location = data.location,
        rainfall = data.rainfall,
        river_water_level = data.river_water_level,
        humidity = data.humidity,
        user_id = user.id

    )
    

    try:
        db.add(new_prediction)
        db.commit()
        db.refresh(new_prediction)
        
        return new_prediction
    except:
        db.rollback()
        raise




#READ ALL
@router.get('/', response_model= list[PredictionResponse],status_code= status.HTTP_200_OK)
def get_all(db : Session = Depends(get_db), user : UserModel= Depends(is_authenticated)):

    # statement = select(Prediction) # this makes a query to fetch all the data from Prediction model

    # predictions = db.scalars(statement).all()

    predictions = db.query(Prediction).filter(Prediction.user_id == user.id).all()

    return predictions


    


#READ ONE
@router.get('/{prediction_id}',response_model=PredictionResponse, status_code= status.HTTP_200_OK)
def get_one(prediction_id:int,
            db : Session = Depends(get_db), user = Depends(is_authenticated)):
    prediction = db.get(Prediction, prediction_id)

    if prediction is None :
        raise HTTPException(status_code=404,detail="not found...")

    return prediction




#Update -- PUT
@router.put('/{prediction_id}',response_model= PredictionResponse, status_code= status.HTTP_201_CREATED)
def update_one(prediction_id : int, data  :  PredictionCreate, db : Session = Depends(get_db), user = Depends(is_authenticated)):
    prediction = db.get(Prediction,prediction_id) # -> id diye database er existing row khuje

 
    if prediction is None:
        raise HTTPException(status_code= 404, detail= "Prediction Not Found.")

    prediction.location = data.location
    prediction.rainfall = data.rainfall
    prediction.river_water_level = data.river_water_level
    prediction.humidity = data.humidity

    try :
        db.commit()
        db.refresh(prediction)
    except:
        db.rollback()
        raise

    return prediction



#Update -- patch

@router.patch('/{prediction_id}', response_model= PredictionResponse, status_code=status.HTTP_201_CREATED)
def update_patch(prediction_id : int , data : PredictionUpdate, db : Session = Depends(get_db), user = Depends(is_authenticated)):
    prediction = db.get(Prediction, prediction_id)


    if prediction is None:
        raise HTTPException(status_code= 404, detail= " Prediction Not Found")

    update_data = data.model_dump(
        exclude_unset= True,
        exclude_none= True
    )

    if not update_data:
        raise HTTPException(
            status_code= status.HTTP_400_BAD_REQUEST,
            detail="No valid field provided for update."
        )

    try :
        for key,value in update_data.items():
            setattr(prediction,key,value)

        db.commit()
        db.refresh(prediction)

    except Exception:
        db.rollback()
        raise

    return prediction




@router.delete('/{prediction_id}',status_code=status.HTTP_204_NO_CONTENT)
def Del(prediction_id : int, db : Session = Depends(get_db), user = Depends(is_authenticated)):
    prediction = db.get(Prediction, prediction_id)

    if prediction is None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail="Prediction Not Found"
        )

    try:
        db.delete(prediction)
        db.commit()

    except Exception:
        db.rollback()
        raise

    return None
