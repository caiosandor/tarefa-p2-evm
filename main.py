import os
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from pydantic import BaseModel, Field

# 1. Configuração do Banco
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:evmpassword@localhost:5432/evm_db")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 2. Modelo de Dados - Equipe de Vôlei EVM
class Jogador(Base):
    __tablename__ = "jogadores"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    posicao = Column(String, nullable=False) # Ex: Levantador, Líbero, Ponteiro...
    numero_camisa = Column(Integer, nullable=False)
    titular = Column(Boolean, default=False)

Base.metadata.create_all(bind=engine)

# 3. Schemas Pydantic
class JogadorBase(BaseModel):
    nome: str = Field(..., min_length=2)
    posicao: str = Field(..., min_length=2)
    numero_camisa: int = Field(..., gt=0)
    titular: bool = False

class JogadorCreate(JogadorBase):
    pass

class JogadorUpdate(BaseModel):
    nome: str | None = None
    posicao: str | None = None
    numero_camisa: int | None = None
    titular: bool | None = None

class JogadorOut(JogadorBase):
    id: int

    class Config:
        from_attributes = True

# 4. App FastAPI
app = FastAPI(title="Equipe de Vôlei EVM API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 5. Endpoints CRUD Completos
@app.post("/jogadores", response_model=JogadorOut, status_code=status.HTTP_201_CREATED)
def criar_jogador(jogador: JogadorCreate, db: Session = Depends(get_db)):
    db_jogador = Jogador(**jogador.model_dump())
    db.add(db_jogador)
    db.commit()
    db.refresh(db_jogador)
    return db_jogador

@app.get("/jogadores", response_model=list[JogadorOut])
def listar_jogadores(db: Session = Depends(get_db)):
    return db.query(Jogador).all()

@app.get("/jogadores/{id}", response_model=JogadorOut)
def buscar_jogador(id: int, db: Session = Depends(get_db)):
    jogador = db.query(Jogador).filter(Jogador.id == id).first()
    if not jogador:
        raise HTTPException(status_code=404, detail="Jogador não encontrado na equipe EVM")
    return jogador

@app.put("/jogadores/{id}", response_model=JogadorOut)
def atualizar_jogador(id: int, jogador_atualizado: JogadorUpdate, db: Session = Depends(get_db)):
    jogador = db.query(Jogador).filter(Jogador.id == id).first()
    if not jogador:
        raise HTTPException(status_code=404, detail="Jogador não encontrado na equipe EVM")
    
    update_data = jogador_atualizado.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(jogador, key, value)
        
    db.commit()
    db.refresh(jogador)
    return jogador

@app.delete("/jogadores/{id}", status_code=status.HTTP_204_NO_CONTENT)
def remover_jogador(id: int, db: Session = Depends(get_db)):
    jogador = db.query(Jogador).filter(Jogador.id == id).first()
    if not jogador:
        raise HTTPException(status_code=404, detail="Jogador não encontrado na equipe EVM")
    db.delete(jogador)
    db.commit()
    return None