from fastapi import FastAPI
from passlib.context import CryptContext
from dotenv import load_dotenv #carrega as variaveis de ambiente
import os 

load_dotenv()

SECRET_KEY  =  os.getenv("SECRET_KEY")#pra fazer esse import de criptgrafia funcionar, tem que pegar a chave secreta nossa
ALGORITHM = os.getenv("ALGORITHM")
ACESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACESS_TOKEN_EXPIRE_MINUTES"))
app = FastAPI()

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

from auth_routes import auth_router
from order_routes import order_router


#/orders

app.include_router(auth_router)
app.include_router(order_router)
