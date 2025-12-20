# models/__init__.py é autossuficiente, ao importar algo, garante que o banco existe e está conectado

from sqlalchemy_utils import database_exists, create_database
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

# Importa os modelos
from models.base import Base
from models.abrigo import Abrigo
from models.animal import Animal

# Define o caminho do banco de dados
db_path = "database/"

# Cria o diretório 'database' caso não exista
# Pacote "os" para manipulação de diretórios independente de sistema operacional
if not os.path.exists(db_path):
   os.makedirs(db_path)

# String da url de conexão local com o SQLite
db_url = 'sqlite:///%s/db.sqlite3' % db_path

# Cria a engine de conexão com o banco
engine = create_engine(db_url, echo=True)

# Instancia um criador de seção com o banco
Session = sessionmaker(bind=engine)

# Cria o banco, caso não exista
if not database_exists(engine.url):
    create_database(engine.url) 

# Cria as tabelas do banco, caso não existam
Base.metadata.create_all(engine)