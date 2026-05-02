from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routes import user, task
from app import auth

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Innovative Backend API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user.router, prefix="/api/v1")
app.include_router(task.router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "API is running", "version": "1.0.0", "status": "healthy"}

@app.get("/favicon.ico")
def favicon():
    return {"ok": True}