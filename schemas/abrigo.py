from pydantic import BaseModel

class AbrigoSchema(BaseModel):
    nome: str
    endereco: str
    responsavel: str
