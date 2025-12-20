# models/__init__.py é autossuficiente.
# Ao importar algo, garante que o banco existe e está conectado.

from sqlalchemy_utils import database_exists, create_database
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

# Importa os elementos do banco para que o SQLAlchemy os reconheça
from models.base import Base
from models.abrigo import Abrigo
from models.animal import Animal

db_path = "database/"

# Cria o diretório 'database' caso não exista
# Pacote "os" para manipulação de diretórios independente de sistema operacional
if not os.path.exists(db_path):
   os.makedirs(db_path)

db_url = 'sqlite:///%s/db.sqlite3' % db_path

# Cria a engine de conexão com o banco
engine = create_engine(db_url, echo=False)

# Instancia um criador de seção com o banco
Session = sessionmaker(bind=engine)

# Cria o banco, caso não exista
if not database_exists(engine.url):
    create_database(engine.url) 

# Cria as tabelas do banco, caso não existam
Base.metadata.create_all(engine)