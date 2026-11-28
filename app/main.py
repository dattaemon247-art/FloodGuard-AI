from fastapi import FastAPI
from app.api.prediction import router as prediction_router
from users.router import user_route as user_routes
from utills.db import Base, engine

Base.metadata.create_all(engine)

app = FastAPI(
    title= "Flood-Guard AI",
    description= "An ai powered flood prediction system",
    version= "1.0.0"
)

@app.get('/')
def get():
    return "Welcome to FloodGuard AI..."

@app.get('/health')
def health_check():
    return{
        "status" : "Healthy"
    }

app.include_router(prediction_router)
app.include_router(user_routes)