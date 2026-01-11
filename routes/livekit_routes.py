from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from livekit import api
import os

router = APIRouter()

class TokenRequest(BaseModel):
    room_name: str
    participant_name: str

@router.post("/api/token")
async def get_token(req: TokenRequest):
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")

    if not api_key or not api_secret:
        raise HTTPException(status_code=500, detail="LiveKit credentials not set")

    grant = api.VideoGrant(room_join=True, room=req.room_name)
    access_token = api.AccessToken(api_key, api_secret, grant=grant, identity=req.participant_name, name=req.participant_name)
    
    return {"token": access_token.to_jwt()}
