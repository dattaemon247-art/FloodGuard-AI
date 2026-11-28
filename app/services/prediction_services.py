from app.schemas.predictions import PredictionCreate, PredictionUpdate
from fastapi import HTTPException

## Temporary Storage
prediction_db = {}

next_id = 1

#CREATE
def create_prediction(data : PredictionCreate):
    global  next_id

    prediction = {
        "id" : next_id,
        **data.model_dump()
    }

    prediction_db[next_id] = prediction

    next_id += 1
    return prediction

#get all predictions
def get_predictions():
    return list(prediction_db.values())

#get one prediction
def get_one(prediction_id : int):
    return prediction_db.get(prediction_id)


## UPDATE --> PUT
def update_pred(prediction_id : int , data : PredictionCreate):
    if prediction_id not in prediction_db:
        raise HTTPException(status_code= 404, detail= "Not Found")

    updated_data = {
        "id" : prediction_id,
        **data.model_dump()
    }

    prediction_db[prediction_id] = updated_data

    return updated_data


#Update one prediction
def update_one(prediction_id : int, data : PredictionUpdate):

    if prediction_id not in prediction_db : 
        return None
    
    stored_data = prediction_db[prediction_id]

    update_data = data.model_dump(exclude_unset= True)

    updateed_data = {
            **stored_data,
            **update_data

        }

    prediction_db[prediction_id] = updateed_data

    return updateed_data


#Delete Prediction 
def Delete_one(prediction_id : int):
    if prediction_id not in prediction_db : 
        raise HTTPException(status_code=404, detail= "Not Found")

    del prediction_db[prediction_id]

    return True