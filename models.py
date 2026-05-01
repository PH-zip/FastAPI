from sqlalchemy import (
    create_engine,
    Column,
    String,
    Integer,
    Boolean,
    Float,
    ForeignKey,
)
from sqlalchemy.orm import declarative_base
from sqlalchemy_utils.types import ChoiceType

db = create_engine(
    "sqlite:///banco.db"
)  # aqui tem que colocar o link do meu banco de dados, mas, ja que é local, é só sqlite

Base = declarative_base()  # base do banco de dados


#  classes/tabelas
#  usuario
class Usuario(Base):
    __tablename__ = "usuarios"

    # oque usuario tem que ter?
    # a string que eu colocar dentro de column é o nome que estara no banco de dados, o segundo é o tipo de dado; ja a variavel é o atributo que acesso no codigo python
    id = Column(
        "id", Integer, primary_key=True, autoincrement=True
    )  # Faz com que a chave seja unica e incremental
    nome = Column("nome", String)
    email = Column(
        "email", String, nullable=False
    )  # Nunca pode ter um usuario sem isso, por isso o nullable false
    senha = Column("senha", String)
    ativo = Column("ativo", Boolean)
    admin = Column("admin", Boolean, default=False)

    def __init__(self, nome, email, senha, ativo=True, admin=False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin
        return self


#  pedidos
class Pedido(Base):
    __tablename__ = "pedidos"

    # As possibilidades fixas tem que ser uma variavel com uma tupla de tuplas, com chave e valor. Garantindo integridade
    # STATUS_PEDIDOS = (
    #     ("PENDENTE", "PENDENTE"),
    #     ("CANCELADO", "CANCELADO"),
    #     ("FINALIZADO", "FINALIZADO"),
    # )

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    status = Column(
        "status", String)
      # pendente, cancelado, finalizado
    usuario = Column("usuario", ForeignKey("usuarios.id"))
    preco = Column("preco", Float)

    def __init__(self, usuario, status="PENDENTE", preco=0):
        self.usuario = usuario
        self.preco = preco
        self.status = status

    # itens =


#  itensPedido


class ItemPedido(Base):
    __tablename__ = "itens_pedido"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    quantidade = Column("quantidade", Integer)
    sabor = Column("sabor", String)
    tamanho = Column("tamanho", String)
    preco_unitario = Column("preco_unitario", Float)
    pedido = Column("pedido", ForeignKey("pedidos.id"))

    def __init__(self, quantidade, sabor, tamanho, preco_unitario, pedido):
        self.quantidade = quantidade
        self.sabor = sabor
        self.tamanho = tamanho
        self.preco_unitario = preco_unitario


# executando a migração do banco de dados(cria de fato o banco de dados)
