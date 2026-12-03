from typing import Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

oauth2_schemas = OAuth2PasswordBearer(tokenUrl="auth/login")

TokenDependency = Annotated[str, Depends(oauth2_schemas)]
