
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy.orm import Session

from app.database import get_db
from app.services import clientes as cliente_service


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
    existente = cliente_service.buscar_por_cnpj(
        db, cliente.cnpj
    )

    if existente:
        raise HTTPException(
            status_code=409,
            detail="CNPJ já cadastrado."
        )

    return cliente_service.cadastrar_cliente(
        db, cliente.model_dump()
    )


@router.get("/", response_model=list[ClienteResponse])
def listar_clientes(db: Session = Depends(get_db)):
    return cliente_service.listar_clientes(db)


@router.get("/{cliente_id}", response_model=ClienteResponse)
def consultar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    cliente = cliente_service.consultar_cliente(
        db, cliente_id
    )

    if cliente is None:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado."
        )

    return cliente
