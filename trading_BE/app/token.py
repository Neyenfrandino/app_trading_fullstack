import os
from datetime import datetime, timedelta
from app.schemas import TokenData
from jose import JWTError, jwt


SECRET_KEY = os.environ["JWT_SECRET_KEY"]
if len(SECRET_KEY.encode("utf-8")) < 32:
    raise RuntimeError("JWT_SECRET_KEY must contain at least 32 bytes")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

'''Lo que haceesta funcion es que recibe la imformacion atraves del parametro data y luego 
    le agrega una nueva llave y le pasa la variable 	
    que hemos creado con el tiempo de expiracion del token luego generamos el jwt y lo retornamos'''

def create_access_token(data:dict):
    to_encode= data.copy()
    expire= datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({'exp': expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def verify_token(token:str, credentials_exception):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
        return token_data
    except JWTError:
        return credentials_exception