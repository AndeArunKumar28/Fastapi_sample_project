from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status
from app.database.database import get_db
from app.schemas.login_schemas import Token, TokenData
from datetime import datetime, timedelta
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRY_MINUTES = 1

def create_access_token(data : dict):
    new_token = data.copy()
    expire = datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRY_MINUTES)
    new_token.update({"exp": expire})
    encode_jwt = jwt.encode(new_token, SECRET_KEY, algorithm=ALGORITHM)
    return encode_jwt

def verify_access_token(token : str, exception_credentials):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        id : str = payload.get("user_id")
        if not id:
            raise exception_credentials
        token_data = TokenData(id =str(id))
    except JWTError as e:
        print(e)
        raise exception_credentials
    return token_data

def get_current_user(token : str = Depends(oauth2_scheme)):
    exception_credentials = HTTPException(status_code=status.HTTP_226_IM_USED, detail=f"Token Expired please relogin with active token", headers={"www-Authenticate":"Bearer"})
    return verify_access_token(token, exception_credentials)