from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/clientes", tags=["Clientes"])

clientes = {}
proximo_id = 1


class Cliente(BaseModel):
    nome: str = Field(min_length=2, max_length=150)
    cnpj: str = Field(min_length=14, max_length=18)
    email: str | None = None


@router.post("/")
def cadastrar_cliente(cliente: Cliente):
    global proximo_id

    for cadastrado in clientes.values():
        if cadastrado["cnpj"] == cliente.cnpj:
            raise HTTPException(status_code=409, detail="CNPJ já cadastrado.")

    novo_cliente = {"id": proximo_id, **cliente.model_dump()}
    clientes[proximo_id] = novo_cliente
    proximo_id += 1

    return novo_cliente


@router.get("/")
def listar_clientes():
    return list(clientes.values())


@router.get("/{cliente_id}")
def consultar_cliente(cliente_id: int):
    cliente = clientes.get(cliente_id)

    if cliente is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado.")

    return cliente