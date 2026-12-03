from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login")
async def auth(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    return {"username": form_data.username}
