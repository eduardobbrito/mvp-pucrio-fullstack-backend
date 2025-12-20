from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum
from datetime import datetime
from models.animal import Animal

class EspecieEnum(str, Enum):
    cachorro = "Cachorro"
    gato = "Gato"

class PorteEnum(str, Enum):
    pequeno = "Pequeno"
    medio = "Médio"
    grande = "Grande"

class StatusEnum(str, Enum):
    disponivel = "Disponível"
    adotado = "Adotado"

class AnimalSchema(BaseModel):
    """Define como um novo animal a ser inserido deve ser representado."""
    abrigo_id: int = Field(..., ge=1, description="ID do abrigo ao qual o animal pertence")
    nome: str = Field(..., description="Nome do animal")
    especie: EspecieEnum = Field(..., description="Espécie do animal (Opções: Cachorro, Gato)")
    idade: int = Field(..., ge=0, description="Idade do animal em anos") 
    porte: PorteEnum = Field(..., description="Porte do animal (Opções: Pequeno, Médio, Grande)")
    foto: Optional[str] = Field(None, description="URL da foto do animal (opcional)")
    status: StatusEnum = Field(StatusEnum.disponivel, description="Status do animal (Opções: Disponível, Adotado)")
    data_adocao: Optional[datetime] = Field(None, description="Data de adoção do animal")

class AnimalBuscaSchema(BaseModel):
    """Define como deve ser a estrutura que representa a busca através do ID na query string."""
    id: int = Field(..., ge=1, description="ID do animal a ser buscado")

class AnimalBuscaPorIDSchema(BaseModel):
    """Define como deve ser a estrutura que representa a busca por ID na rota (path)."""
    animal_id: int = Field(..., ge=1, description="ID do animal a ser buscado")

class AnimalViewSchema(BaseModel):
    id: int = Field(..., ge=1, description="ID único do animal")
    nome: str = Field(..., description="Nome do animal")
    especie: EspecieEnum = Field(..., description="Espécie do animal")
    idade: int = Field(..., ge=0, description="Idade do animal")
    porte: PorteEnum = Field(..., description="Porte do animal")
    foto: Optional[str] = Field(None, description="URL da foto do animal")
    abrigo_id: int = Field(..., ge=1, description="ID do abrigo ao qual o animal pertence")
    status: StatusEnum = Field(..., description="Status do animal (Opções: Disponível, Adotado)")
    data_adocao: Optional[datetime] = None 

class ListagemAnimaisSchema(BaseModel):
    """Define como uma listagem de animais será retornada."""
    animais: List[AnimalViewSchema]

class AnimalDelSchema(BaseModel):
    """Define como deve ser a estrutura do dado retornado após uma requisição de remoção."""
    message: str = Field(..., description="Mensagem de status da operação")
    nome: str = Field(..., description="Nome do animal que foi removido")

def apresenta_animal(animal: Animal):
    """Retorna uma representação do animal seguindo o schema definido em AnimalViewSchema."""
    return {
        "id": animal.id,
        "nome": animal.nome,
        "especie": animal.especie,
        "idade": animal.idade,
        "porte": animal.porte,
        "foto": animal.foto if animal.foto else None,
        "abrigo_id": animal.abrigo_id,
        "status": animal.status,
        "data_adocao": animal.data_adocao
    }

def apresenta_animais(animais: List[Animal]):
    """Retorna uma representação da listagem de animais seguindo o schema definido em ListagemAnimaisSchema."""
    result = []
    for animal in animais:
        result.append({
            "id": animal.id,
            "nome": animal.nome,
            "especie": animal.especie,
            "idade": animal.idade,
            "porte": animal.porte,
            "foto": animal.foto if animal.foto else None,
            "abrigo_id": animal.abrigo_id,
            "status": animal.status,
            "data_adocao": animal.data_adocao
        })

    return {"animais": result}