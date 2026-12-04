
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
import app.models.cliente
import app.models.obrigacao
from main import app


engine_teste = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

SessionTeste = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine_teste,
)


def substituir_get_db():
    db = SessionTeste()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = substituir_get_db

client = TestClient(app)


@pytest.fixture(autouse=True)
def limpar_banco():
    Base.metadata.drop_all(bind=engine_teste)
    Base.metadata.create_all(bind=engine_teste)
    yield


def test_cadastrar_cliente():
    resposta = client.post(
        "/clientes/",
        json={
            "nome": "Mercado Horizonte Ltda.",
            "cnpj": "12345678000199",
            "email": "teste@exemplo.com",
        },
    )

    assert resposta.status_code == 200
    dados = resposta.json()
    assert dados["id"] == 1
    assert dados["nome"] == "Mercado Horizonte Ltda."


def test_impedir_cnpj_duplicado():
    dados = {
        "nome": "Mercado Horizonte Ltda.",
        "cnpj": "12345678000199",
        "email": "teste@exemplo.com",
    }

    primeira = client.post("/clientes/", json=dados)
    segunda = client.post("/clientes/", json=dados)

    assert primeira.status_code == 200
    assert segunda.status_code == 409
    assert segunda.json()["detail"] == "CNPJ já cadastrado."


def test_listar_clientes():
    client.post(
        "/clientes/",
        json={
            "nome": "Mercado Horizonte Ltda.",
            "cnpj": "12345678000199",
            "email": "teste@exemplo.com",
        },
    )

    resposta = client.get("/clientes/")

    assert resposta.status_code == 200
    assert len(resposta.json()) == 1
    assert resposta.json()[0]["cnpj"] == "12345678000199"


def test_consultar_cliente_inexistente():
    resposta = client.get("/clientes/999")

    assert resposta.status_code == 404
    assert resposta.json()["detail"] == "Cliente não encontrado."
