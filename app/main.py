from fastapi import FastAPI
from app.api.routes import auth, projects

app = FastAPI(title="PredictApp API")

app.include_router(auth.router)
app.include_router(projects.router)

@app.get("/")
def root():
    return {"message": "PredictApp API funcionando correctamente"}