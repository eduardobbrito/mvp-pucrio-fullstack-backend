from pydantic import BaseModel, Field
from typing import List
from models.animal import Animal

class AnimalSchema(BaseModel):
    """Define como um novo animal a ser inserido deve ser representado."""
    abrigo_id: int = 1
    nome: str = "Rex"
    especie: str = "Cachorro"
    idade: int = 2
    porte: str = "Médio"
    foto: str = "https://via.placeholder.com/150"

class AnimalBuscaSchema(BaseModel):
    """Define como deve ser a estrutura que representa a busca através do ID do animal."""
    id: int = 1

class AnimalBuscaPorIDSchema(BaseModel):
    """Define como deve ser a estrutura que representa a busca por ID na rota (path)."""
    animal_id: int = Field(..., description="ID do animal a ser buscado")

class AnimalViewSchema(BaseModel):
    """Define como um animal será retornado: animal + id."""
    id: int = 1
    nome: str = "Rex"
    especie: str = "Cachorro"
    idade: int = 2
    porte: str = "Grande"
    foto: str = "url_da_foto"
    status: str = "Disponível"
    abrigo_id: int = 1

class ListagemAnimaisSchema(BaseModel):
    """Define como uma listagem de animais será retornada."""
    animais: List[AnimalViewSchema]

class AnimalDelSchema(BaseModel):
    """Define como deve ser a estrutura do dado retornado após uma requisição de remoção."""
    message: str
    nome: str

def apresenta_animais(animais: List[Animal]):
    """Retorna uma representação do animal seguindo o schema definido em AnimalViewSchema."""
    result = []
    for animal in animais:
        result.append({
            "id": animal.id,
            "nome": animal.nome,
            "especie": animal.especie,
            "idade": animal.idade,
            "porte": animal.porte,
            "foto": animal.foto,
            "status": animal.status,
            "abrigo_id": animal.abrigo_id
        })

    return {"animais": result}

def apresenta_animal(animal: Animal):
    """Retorna uma representação do animal seguindo o schema definido em AnimalViewSchema."""
    return {
        "id": animal.id,
        "nome": animal.nome,
        "especie": animal.especie,
        "idade": animal.idade,
        "porte": animal.porte,
        "foto": animal.foto,
        "status": animal.status,
        "abrigo_id": animal.abrigo_id
    }