from jose import JWTError,jwt
from datetime import datetime,timedelta,timezone
from fastapi import Depends,HTTPException
from . import schemas,database,models
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import session
from .config import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='login') # look yaha par token missing hota hai toh automatiically 401 means not authenicate iske wajah se show karta hai 

SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes

def create_access_token(data:dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp" : expire})

    encoded_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

    return encoded_jwt

def verify_access_token(token:str, credentials_exception):

    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])

        id:str = payload.get("user_id")

        if id is None:
            raise credentials_exception
        token_data = schemas.tokendata(id= id)
    except JWTError:
        raise credentials_exception

    return token_data

def get_current_user(token:str = Depends(oauth2_scheme),db:session = Depends(database.get_db)):
    credentials_exception = HTTPException(status_code=401,detail=f"could not validate credentials",headers={"www-authenticate":"Bearer"})

    Token = verify_access_token(token,credentials_exception)

    user = db.query(models.User).filter(models.User.id == Token.id).first()

    return user