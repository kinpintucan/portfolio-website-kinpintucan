from fastapi import FastAPI
from app.routers import weather

app = FastAPI(title='Kin Pintucan Portfolio')

# Router are here
app.include_router(weather.router, prefix='/api/weather', tags=['Weather'])


@app.get('/')
def read_root():
    return {"message": "Welcome to Kin Pintucan's Portfolio API!"}
