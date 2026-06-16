import os
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Aponta para o banco de testes (Porta 5433) localmente
os.environ["DATABASE_URL"] = "postgresql://postgres:evmpassword@localhost:5433/evm_test_db"

from main import app, Base, get_db

engine = create_engine(os.environ["DATABASE_URL"])
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture()
def client():
    Base.metadata.create_all(bind=engine)
    
    def override_get_db():
        try:
            db = TestingSessionLocal()
            yield db
        finally:
            db.close()
            
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as test_client:
        yield test_client
        
    Base.metadata.drop_all(bind=engine)
    app.dependency_overrides.clear()

@pytest.fixture()
def jogador_existente(client):
    response = client.post("/jogadores", json={
        "nome": "Carlos", 
        "posicao": "Levantador", 
        "numero_camisa": 1,
        "titular": True
    })
    return response.json()