from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.cliente import Cliente as ClienteModel

router = APIRouter(prefix="/clientes", tags=["Clientes"])


class ClienteCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=150)
    cnpj: str = Field(min_length=14, max_length=18)
    email: str | None = None


class ClienteResponse(BaseModel):
    id: int
    nome: str
    cnpj: str
    email: str | None

    model_config = ConfigDict(from_attributes=True)


@router.post("/", response_model=ClienteResponse)
def cadastrar_cliente(
    cliente: ClienteCreate,
    db: Session = Depends(get_db)
):
    existente = db.query(ClienteModel).filter(
        ClienteModel.cnpj == cliente.cnpj
    ).first()

    if existente:
        raise HTTPException(
            status_code=409,
            detail="CNPJ já cadastrado."
        )

    novo_cliente = ClienteModel(**cliente.model_dump())

    db.add(novo_cliente)
    db.commit()
    db.refresh(novo_cliente)

    return novo_cliente


@router.get("/", response_model=list[ClienteResponse])
def listar_clientes(db: Session = Depends(get_db)):
    return db.query(ClienteModel).all()


@router.get("/{cliente_id}", response_model=ClienteResponse)
def consultar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    cliente = db.query(ClienteModel).filter(
        ClienteModel.id == cliente_id
    ).first()

    if cliente is None:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado."
        )

    return cliente