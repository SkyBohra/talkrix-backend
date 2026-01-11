from fastapi import APIRouter, HTTPException, status, Depends
from models import UserCreate, UserInDB, Token
from database import get_database
from auth_utils import get_password_hash, verify_password, create_access_token
from bson import ObjectId

router = APIRouter()

@router.post("/auth/signup", response_model=Token)
async def signup(user: UserCreate):
    db = get_database()
    # Check if user exists
    existing_user = await db.users.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    hashed_password = get_password_hash(user.password)
    user_in_db = UserInDB(
        **user.dict(),
        hashed_password=hashed_password
    )
    
    result = await db.users.insert_one(user_in_db.dict(by_alias=True, exclude={"id"}))
    
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/auth/login", response_model=Token)
async def login(user: UserCreate):
    db = get_database()
    user_doc = await db.users.find_one({"email": user.email})
    if not user_doc or not verify_password(user.password, user_doc["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}
