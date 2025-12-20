from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship
from models.base import Base

class Abrigo(Base):
    __tablename__ = 'abrigo'

    id = Column(Integer, primary_key=True)
    nome = Column(String(140), unique=True, nullable=False)
    endereco = Column(String(200))
    responsavel = Column(String(100))

    # Relacionamento: Um abrigo tem muitos animais
    # cascade='all, delete' remove os animais caso o abrigo seja deletado
    animais = relationship("Animal", back_populates="abrigo", cascade="all, delete-orphan")

    def __repr__(self):
        return f"Abrigo(id={self.id}, nome={self.nome})"