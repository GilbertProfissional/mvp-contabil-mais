from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.cliente import Cliente
from app.models.obrigacao import ObrigacaoMensal

router = APIRouter(
    prefix="/obrigacoes",
    tags=["Obrigações Mensais"]
)


class ObrigacaoCreate(BaseModel):
    cliente_id: int
    competencia: str = Field(pattern=r"^\d{4}-(0[1-9]|1[0-2])$")
    prazo_entrega: date
    status: str = "Pendente"


class ObrigacaoResponse(BaseModel):
    id: int
    cliente_id: int
    competencia: str
    prazo_entrega: date
    status: str

    model_config = ConfigDict(from_attributes=True)


@router.post("/", response_model=ObrigacaoResponse)
def cadastrar_obrigacao(
    obrigacao: ObrigacaoCreate,
    db: Session = Depends(get_db)
):
    cliente = db.query(Cliente).filter(
        Cliente.id == obrigacao.cliente_id
    ).first()

    if cliente is None:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado."
        )

    existente = db.query(ObrigacaoMensal).filter(
        ObrigacaoMensal.cliente_id == obrigacao.cliente_id,
        ObrigacaoMensal.competencia == obrigacao.competencia
    ).first()

    if existente:
        raise HTTPException(
            status_code=409,
            detail="Já existe uma obrigação para este cliente e competência."
        )

    nova_obrigacao = ObrigacaoMensal(**obrigacao.model_dump())

    db.add(nova_obrigacao)
    db.commit()
    db.refresh(nova_obrigacao)

    return nova_obrigacao


@router.get("/", response_model=list[ObrigacaoResponse])
def listar_obrigacoes(db: Session = Depends(get_db)):
    return db.query(ObrigacaoMensal).all()


@router.get("/{obrigacao_id}", response_model=ObrigacaoResponse)
def consultar_obrigacao(
    obrigacao_id: int,
    db: Session = Depends(get_db)
):
    obrigacao = db.query(ObrigacaoMensal).filter(
        ObrigacaoMensal.id == obrigacao_id
    ).first()

    if obrigacao is None:
        raise HTTPException(
            status_code=404,
            detail="Obrigação não encontrada."
        )

    return obrigacao