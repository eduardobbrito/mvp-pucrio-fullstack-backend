from sqlalchemy import Column, String, Integer, UniqueConstraint
from sqlalchemy.orm import relationship
from models.base import Base

class Abrigo(Base):
    """
    Classe que representa a entidade Abrigo no banco de dados.

    Atributos:
        id (int): Identificador único do abrigo.
        nome (str): Nome do abrigo.
        endereco (str): Endereço físico do abrigo.
        responsavel (str): Nome da pessoa responsável.
        animais (list): Lista de animais associados a este abrigo.
    """
    __tablename__ = 'abrigo'
    __table_args__ = (
        UniqueConstraint('nome', 'endereco', name='uc_abrigo_nome_endereco'),
    )

    id = Column(Integer, primary_key=True)
    nome = Column(String(140))
    endereco = Column(String(140))
    responsavel = Column(String(140))

    # Relacionamento 1:N com a tabela Animal: Um abrigo tem muitos animais.
    # cascade="all, delete-orphan": Garante a integridade referencial ao deletar um abrigo,
    # removendo os animais caso o abrigo seja deletado.
    animais = relationship(
        "Animal",
        back_populates="abrigo",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        """
        Retorna uma representação legível da instância do Abrigo.
        """
        return f"Abrigo(id={self.id}, nome={self.nome})"