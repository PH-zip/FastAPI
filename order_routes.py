from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
order_router = APIRouter(prefix="/pedidos", tags=["pedidos"])
from dependencies import pegar_sessao
from schemas import PedidoSchema
from models import Pedido

@order_router.get(
    "/"
)  # @ decorator atribui uma funcionalidade nova para oque estamos criando
async def pedidos():
    """ "
    Essa é a rota padrão de pedidos
    """
    return {"Mensagem": "Você acessou a rota de pedidos"}



@order_router.post("/pedido")

async def criar_pedido(PedidoSchema: PedidoSchema, session: Session=Depends(pegar_sessao)):
    novo_pedido = Pedido(usuario=PedidoSchema.usuario)
    session.add(novo_pedido)
    session.commit()
    return{"mensagem": f"Pedido criado com sucesso. ID do pedido: {novo_pedido.id}"}