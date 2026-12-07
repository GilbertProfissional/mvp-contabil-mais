from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path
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


@app.api_route("/health", methods=["GET", "HEAD"])
def verificar_sistema():
    return {"status": "online"}
@app.get("/painel", include_in_schema=False)
def exibir_painel():
    caminho = Path(__file__).resolve().parent / "app" / "templates" / "painel.html"
    return FileResponse(caminho)