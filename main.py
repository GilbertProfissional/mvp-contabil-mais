from fastapi import FastAPI
from app.routers import clientes

app = FastAPI(
    title="Contábil Mais Assessoria",
    description="Sistema de gestão de documentos e obrigações contábeis.",
    version="1.0.0"
)

app.include_router(clientes.router)


@app.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo ao Contábil Mais Assessoria!",
        "status": "Sistema funcionando"
    }


@app.get("/health")
def verificar_sistema():
    return {"status": "online"}