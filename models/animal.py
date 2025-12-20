from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from models.base import Base

class Animal(Base):
    """
    Classe que representa a entidade Animal no banco de dados.

    Atributos:
        id (int): Identificador único do animal.
        nome (str): Nome do animal.
        especie (str): Espécie (Cachorro, Gato).
        idade (int): Idade estimada em anos.
        porte (str): Porte físico (Pequeno, Médio, Grande).
        foto (str): URL ou caminho da foto do animal.
        status (str): Status de adoção (Disponível, Adotado).
        data_cadastro (datetime): Data de inserção no sistema.
        data_adocao (datetime): Data em que o animal foi adotado.
        abrigo_id (int): Chave estrangeira para o abrigo responsável.
        abrigo (Abrigo): Objeto de relacionamento com a tabela Abrigo.
    """
    __tablename__ = 'animal'
    __table_args__ = (
        UniqueConstraint('nome', 'especie', 'abrigo_id', name='uc_animal_nome_especie_abrigo'),
    )

    id = Column(Integer, primary_key=True)
    nome = Column(String(140), nullable=False)
    especie = Column(String(50))
    idade = Column(Integer)
    porte = Column(String(50))
    foto = Column(String(200))
    status = Column(String(50), default="Disponível")

    # default=datetime.now permite cadastrar a data atual automaticamente no momento da criação do registro
    data_cadastro = Column(DateTime, default=datetime.now)
    
    # nullable=True pois o animal ainda não foi adotado ao ser criado
    data_adocao = Column(DateTime, nullable=True)

    abrigo_id = Column(Integer, ForeignKey("abrigo.id"), nullable=False)
    abrigo = relationship("Abrigo", back_populates="animais")

    # __repr__ no lugar de __init__ pois a classe Base já possui um __init__ padrão
    # __repr__ (representação) é usado para representar o objeto como string e auxiliar na visualização do conteúdo e na depuração
    def __repr__(self):
        """
        Retorna uma representação legível da instância do Animal.
        """
        return f"Animal(id={self.id}, nome={self.nome}, cadastro={self.data_cadastro})"