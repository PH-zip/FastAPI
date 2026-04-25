from fastapi import APIRouter

order_router = APIRouter(prefix= "/pedidos", tags = ["pedidos"])

@order_router.get("/") //@ decorator atribui uma funcionalidade nova para oque estamos criando

