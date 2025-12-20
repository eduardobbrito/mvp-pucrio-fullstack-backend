from pydantic import BaseModel, Field
from typing import List
from models.abrigo import Abrigo

class AbrigoSchema(BaseModel):
    """Define como um novo abrigo a ser inserido deve ser representado."""
    nome: str = Field(..., description="Nome do abrigo")
    endereco: str = Field(..., description="Endereço completo do abrigo")
    responsavel: str = Field(..., description="Nome do responsável pelo abrigo")

class AbrigoBuscaSchema(BaseModel):
    """Define como deve ser a estrutura que representa a busca através do ID na query string."""
    id: int = Field(..., ge=1, description="ID do abrigo a ser buscado")

class AbrigoBuscaPorIDSchema(BaseModel):
    """Define como deve ser a estrutura que representa a busca por ID na rota (path)."""
    abrigo_id: int = Field(..., ge=1, description="ID do abrigo a ser buscado")

class AbrigoViewSchema(BaseModel):
    """Define como um abrigo será retornado: abrigo + id."""
    id: int = Field(..., ge=1, description="ID único do abrigo")
    nome: str = Field(..., description="Nome do abrigo")
    endereco: str = Field(..., description="Endereço completo do abrigo")
    responsavel: str = Field(..., description="Nome do responsável")

class ListagemAbrigosSchema(BaseModel):
    """Define como uma listagem de abrigos será retornada."""
    abrigos: List[AbrigoViewSchema]

class AbrigoDelSchema(BaseModel):
    """Define como deve ser a estrutura do dado retornado após uma requisição de remoção."""
    message: str = Field(..., description="Mensagem de status da operação")
    nome: str = Field(..., description="Nome do abrigo que foi removido")

def apresenta_abrigos(abrigos: List[Abrigo]):
    """Retorna uma representação de lista de abrigos seguindo o schema definido em ListagemAbrigosSchema."""
    result = []
    for abrigo in abrigos:
        result.append({
            "id": abrigo.id,
            "nome": abrigo.nome,
            "endereco": abrigo.endereco,
            "responsavel": abrigo.responsavel,
        })

    return {"abrigos": result}

def apresenta_abrigo(abrigo: Abrigo):
    """Retorna uma representação do abrigo seguindo o schema definido em AbrigoViewSchema."""
    return {
        "id": abrigo.id,
        "nome": abrigo.nome,
        "endereco": abrigo.endereco,
        "responsavel": abrigo.responsavel,
    }