from fastapi import APIRouter, Depends, HTTPException
from models import Usuario
from dependencies import pegar_sessao
from main import bcrypt_context, ALGORITHM, ACESS_TOKEN_EXPIRE_MINUTES, SECRET_KEY
from schemas import UsuarioSchema, LoginSchema
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
auth_router = APIRouter(prefix="/auth", tags=["auth"])


def criar_token(id_usuario, duracao_token= timedelta(minutes = ACESS_TOKEN_EXPIRE_MINUTES)): 
    
    data_expiracao = datetime.now(timezone.utc) + timedelta(minutes = duracao_token)
    dic_info = {"sub": id_usuario, "exp": data_expiracao}
    jwt_codificado = jwt.encode(dic_info, SECRET_KEY, ALGORITHM)    
    
    return jwt_codificado


def autenticar_usuario(email, senha, session):
    usuario = session.query(Usuario).filter(Usuario.email == email).first()
    if not usuario: 
        return False
    elif not bcrypt_context.verify(senha, usuario.senha):
        return False
    return usuario


@auth_router.get("/")
async def autenticar():
    return {
        "Mensagem": "Voce acessou a rota padrão de autentificação",
        "autenticado": False,
    }


@auth_router.post("/criar_conta")
async def criar_conta(usuario_schema: UsuarioSchema, session=Depends(pegar_sessao)):
    usuario = (
        session.query(Usuario).filter(Usuario.email == usuario_schema.email).first()
    )
    if usuario:
        # existe o usuario
        raise HTTPException(
            status_code=400, detail="Email do usuario ja cadastrato"
        )  # sempre que o usuario fizer algo que ta errado ou não queremos, usar raise

    else:
        senha_criptografada = bcrypt_context.hash(usuario_schema.senha)

        novo_usuario = Usuario(
            usuario_schema.nome,
            usuario_schema.email,
            senha_criptografada,
            usuario_schema.ativo,
            usuario_schema.admin,
        )
        session.add(novo_usuario)
        session.commit()
        return {
            "Mensagem": f"O usuario foi cadastrado com sucesso {usuario_schema.email}"
        }


# login -> email e senha -> token JWT
@auth_router.post("/login")
async def login(login_schema: LoginSchema, session: Session = Depends(pegar_sessao)):
    usuario = autenticar_usuario(login_schema.email, login_schema.senha, session)
    if not usuario:
        raise HTTPException(
            status_code=400, detail="Usuario não encontrado ou credenciais incorretas"
        )  # sempre que o usuario fizer algo que ta errado ou não queremos, usar raise
    else:
        acess_token = criar_token(usuario.id)
        refresh_token = criar_token(usuario.id)
        return {"acess_token": acess_token, "token_type": "Bearer"}
        # JWT BEARER
        # headers = {"Acess-token"}

        # ORM (OBJECT RELETADED MODELS) PROCURAR EXPLIAÇÃO MELHOR SOBRE
