from pydantic import BaseModel
from typing import Optional, List
from models.abrigo import Abrigo

class AbrigoSchema(BaseModel):
    nome: str = "Abrigo São Francisco"
    endereco: str = "Rua dos Animais, 123"
    responsavel: str = "Ana Maria"

class AbrigoBuscaSchema(BaseModel):
    id: int = 1

class ListagemAbrigosSchema(BaseModel):
    abrigos: List[AbrigoSchema]

class AbrigoViewSchema(BaseModel):
    id: int = 1
    nome: str = "Abrigo São Francisco"
    endereco: str = "Rua dos Animais, 123"
    responsavel: str = "Ana Maria"

class AbrigoDelSchema(BaseModel):
    message: str
    nome: str

def apresenta_abrigos(abrigos: List[Abrigo]):
    result = []
    # Converte a lista de objetos Abrigo em uma lista de dicionários
    for abrigo in abrigos:
        result.append({
            "id": abrigo.id,
            "nome": abrigo.nome,
            "endereco": abrigo.endereco,
            "responsavel": abrigo.responsavel,
        })

    return {"abrigos": result}

def apresenta_abrigo(abrigo: Abrigo):
    return {
        "id": abrigo.id,
        "nome": abrigo.nome,
        "endereco": abrigo.endereco,
        "responsavel": abrigo.responsavel,
    }