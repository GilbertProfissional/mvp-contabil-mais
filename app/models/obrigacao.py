from sqlalchemy import Column, Integer, String, Date, ForeignKey
from app.database import Base


class ObrigacaoMensal(Base):
    __tablename__ = "obrigacoes_mensais"

    id = Column(Integer, primary_key=True, index=True)

    cliente_id = Column(
        Integer,
        ForeignKey("clientes.id"),
        nullable=False
    )

    competencia = Column(String(7), nullable=False)
    prazo_entrega = Column(Date, nullable=False)
    status = Column(String(30), nullable=False, default="Pendente")