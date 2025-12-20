from pydantic import BaseModel
from typing import Optional, List
from models.animal import Animal

class AnimalSchema(BaseModel):
    abrigo_id: int
    nome: str
    especie: str = "Não informada"
    idade: int = 0
    porte: str = "Médio"
    foto: str = "https://via.placeholder.com/150"

class AnimalBuscaSchema(BaseModel):
    id: int

class ListagemAnimaisSchema(BaseModel):
    animais: List[AnimalSchema]

class AnimalViewSchema(BaseModel):
    id: int = 1
    nome: str = "Rex"
    especie: str = "Cachorro"
    idade: int = 2
    porte: str = "Grande"
    foto: str = "url_da_foto"
    status: str = "Disponível"
    abrigo_id: int = 1
    
class AnimalDelSchema(BaseModel):
    message: str
    nome: str

def apresenta_animais(animais: List[Animal]):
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