from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"

def test_criar_transacao():
    payload = {
        "usuario": "EmpresaX",
        "valor": 5000.00,
        "tipo": "credito"
    }
    response = client.post("/transacoes/", json=payload)
    assert response.status_code == 201
    assert response.json()["valor"] == 5000.00
    assert response.json()["id"] is not None

def test_valor_negativo():
    payload = {
        "usuario": "Fraudador",
        "valor": -100.00,
        "tipo": "debito"
    }
    response = client.post("/transacoes/", json=payload)
    assert response.status_code == 400
