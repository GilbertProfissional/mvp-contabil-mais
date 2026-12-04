from fastapi import FastAPI
from app.database import Base, engine
from app.models import cliente, obrigacao
from app.routers import clientes, obrigacoes

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Contábil Mais Assessoria",
    description="Sistema de gestão de documentos e obrigações contábeis.",
    version="1.0.0"
)

app.include_router(clientes.router)
app.include_router(obrigacoes.router)


@app.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo ao Contábil Mais Assessoria!",
        "status": "Sistema funcionando"
    }


@app.get("/health")
def verificar_sistema():
    return {"status": "online"}