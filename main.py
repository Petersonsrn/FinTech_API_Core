from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
from datetime import datetime

# Inicializa o APP
app = FastAPI(
    title="FinTech Core API",
    description="API de Processamento de Transações Financeiras Seguras",
    version="1.0.0"
)

# Modelo de Dados (Pydantic garante que os dados cheguem certos)
class Transacao(BaseModel):
    id: Optional[int] = None
    usuario: str
    valor: float
    tipo: str  # 'credito' ou 'debito'
    timestamp: datetime = datetime.now()

# Banco de Dados Simulado (Em memória)
db_transacoes = []

@app.get("/")
def home():
    return {"status": "online", "message": "Sistema Financeiro Operacional 🚀", "docs": "/docs"}

@app.post("/transacoes/", response_model=Transacao, status_code=201)
def criar_transacao(transacao: Transacao):
    # Regra de Negócio: Não aceitar valores negativos
    if transacao.valor <= 0:
        raise HTTPException(status_code=400, detail="Valor deve ser positivo")
    
    transacao.id = len(db_transacoes) + 1
    db_transacoes.append(transacao)
    return transacao

@app.get("/transacoes/", response_model=List[Transacao])
def listar_transacoes():
    return db_transacoes

@app.get("/analytics/saldo/{usuario}")
def calcular_saldo(usuario: str):
    saldo = 0.0
    encontrou = False
    for t in db_transacoes:
        if t.usuario == usuario:
            encontrou = True
            if t.tipo == 'credito':
                saldo += t.valor
            elif t.tipo == 'debito':
                saldo -= t.valor
    
    if not encontrou:
        return {"usuario": usuario, "status": "Sem movimentações"}
        
    return {"usuario": usuario, "saldo_atual": saldo, "moeda": "BRL"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
