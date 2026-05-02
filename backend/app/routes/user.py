from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas, database, auth

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db), api_key: str = Depends(auth.verify_api_key)):
    try:
        hashed = auth.hash_password(user.password)
        new_user = models.User(username=user.username, password=hashed)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return {"msg": "User created", "id": new_user.id, "username": new_user.username}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db), api_key: str = Depends(auth.verify_api_key)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()

    if not db_user or not auth.verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = auth.create_token({"user_id": db_user.id, "role": db_user.role})
    return {"access_token": token}