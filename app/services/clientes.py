
from sqlalchemy.orm import Session

from app.models.cliente import Cliente


def buscar_por_cnpj(db: Session, cnpj: str):
    return db.query(Cliente).filter(
        Cliente.cnpj == cnpj
    ).first()


def cadastrar_cliente(db: Session, dados: dict):
    novo_cliente = Cliente(**dados)

    db.add(novo_cliente)
    db.commit()
    db.refresh(novo_cliente)

    return novo_cliente


def listar_clientes(db: Session):
    return db.query(Cliente).all()


def consultar_cliente(db: Session, cliente_id: int):
    return db.query(Cliente).filter(
        Cliente.id == cliente_id
    ).first()
