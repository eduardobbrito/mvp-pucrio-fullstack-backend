from flask_openapi3 import OpenAPI, Info, Tag
from flask_cors import CORS
from flask import redirect
from sqlalchemy.exc import IntegrityError
from datetime import datetime

# Ao importar 'models', o script __init__.py é executado, 
# garantindo que o banco e as tabelas sejam criados.

from models import Session, Abrigo, Animal
from schemas.abrigo import *
from schemas.animal import *
from schemas.error import ErrorSchema

info = Info(title="API de Gestão de Animais e Abrigos", version="1.0.0")
app = OpenAPI(__name__, info=info)
CORS(app)

# Tags para agrupamento das rotas na doc
home_tag = Tag(name="Documentação", description="Documentação com Swagger")
get_tag = Tag(name="GET - Consultas", description="Operações de leitura e consulta de dados")
post_tag = Tag(name="POST - Criação", description="Operações de criação de novos recursos")
put_tag = Tag(name="PUT - Atualização", description="Operações de atualização de recursos existentes")
delete_tag = Tag(name="DELETE - Remoção", description="Operações de remoção de recursos")

@app.get('/', tags=[home_tag])
def home():
    """Redireciona para /openapi/swagger para visualização da documentação."""
    return redirect('/openapi/swagger')

# ------------------- ROTAS DE ABRIGO -------------------

@app.post('/abrigo', tags=[post_tag],
          responses={"201": AbrigoViewSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_abrigo(body: AbrigoSchema):
    """Adiciona um novo Abrigo."""
    session = Session()
    try:
        novo_abrigo = Abrigo(
            nome=body.nome,
            endereco=body.endereco,
            responsavel=body.responsavel
        )
        session.add(novo_abrigo)
        session.commit()
        return apresenta_abrigo(novo_abrigo), 201

    except IntegrityError as e:
        session.rollback()
        error_msg = "Abrigo de mesmo nome e endereço já salvo na base."
        return {"message": error_msg}, 409

    except Exception as e:
        session.rollback()
        return {"message": str(e)}, 400
    finally:
        session.close()

@app.get('/abrigos', tags=[get_tag],
         responses={"200": ListagemAbrigosSchema, "404": ErrorSchema})
def get_abrigos():
    """Retorna listagem de todos os abrigos."""
    session = Session()
    try:
        abrigos = session.query(Abrigo).all()
        if not abrigos:
            return {"abrigos": []}, 200
        return apresenta_abrigos(abrigos), 200
    finally:
        session.close()

@app.delete('/abrigo/<abrigo_id>', tags=[delete_tag],
            responses={"200": AbrigoDelSchema, "404": ErrorSchema})
def delete_abrigo(path: AbrigoBuscaPorIDSchema):
    """Deleta um abrigo a partir do id informado e, em cascata, seus animais."""
    abrigo_id = path.abrigo_id
    session = Session()
    try:
        abrigo = session.query(Abrigo).filter(Abrigo.id == abrigo_id).first()
        if not abrigo:
            return {"message": "Abrigo não encontrado"}, 404
        
        session.delete(abrigo)
        session.commit()
        return {"message": "Abrigo removido", "nome": abrigo.nome}, 200
    except Exception as e:
        session.rollback()
        return {"message": str(e)}, 400
    finally:
        session.close()

@app.get('/abrigo/<abrigo_id>', tags=[get_tag],
         responses={"200": AbrigoViewSchema, "404": ErrorSchema})
def get_abrigo(path: AbrigoBuscaPorIDSchema):
    """Busca um abrigo específico pelo ID."""
    session = Session()

    # `flask-openapi3` valida o parâmetro da URL e o adiciona em `path`
    try:
        abrigo = session.query(Abrigo).filter(Abrigo.id == path.abrigo_id).first()

        if not abrigo:
            return {"message": "Abrigo não encontrado na base."}, 404
        
        return apresenta_abrigo(abrigo), 200
    except Exception as e:
        return {"message": str(e)}, 400
    finally:
        session.close()

# ------------------- ROTAS DE ANIMAL -------------------

@app.post('/animal', tags=[post_tag],
          responses={"201": AnimalViewSchema, "400": ErrorSchema})
def add_animal(body: AnimalSchema):
    """Cria um novo animal vinculado a um abrigo."""
    session = Session()

    # Verifica se o abrigo existe antes de adicionar o animal
    try:
        abrigo = session.query(Abrigo).filter(Abrigo.id == body.abrigo_id).first()
        if not abrigo:
            return {"message": "Abrigo informado não existe"}, 400

        novo_animal = Animal(
            nome=body.nome,
            especie=body.especie,
            idade=body.idade,
            porte=body.porte,
            foto=body.foto if body.foto else None,
            abrigo_id=body.abrigo_id,
            status=body.status
        )

        session.add(novo_animal)
        session.commit()
        return apresenta_animal(novo_animal), 201
    
    except IntegrityError as e:
        session.rollback()
        error_msg = "Animal de mesmo nome e espécie já salvo no abrigo."
        return {"message": error_msg}, 409

    except Exception as e:
        session.rollback()
        return {"message": str(e)}, 400
    finally:
        session.close()

@app.get('/animal/<animal_id>', tags=[get_tag],
         responses={"200": AnimalViewSchema, "404": ErrorSchema})
def get_animal(path: AnimalBuscaPorIDSchema):
    """Busca um Animal específico por ID."""

    session = Session()
    try:
        animal = session.query(Animal).filter(Animal.id == path.animal_id).first()

        if not animal:
            return {"message": "Animal não encontrado na base."}, 404

        return apresenta_animal(animal), 200
    except Exception as e:
        return {"message": str(e)}, 400
    finally:
        session.close()

@app.get('/animais', tags=[get_tag],
         responses={"200": ListagemAnimaisSchema, "404": ErrorSchema})
def get_animais():
    """Retorna listagem de todos os animais."""
    session = Session()
    try:
        animais = session.query(Animal).all()
        if not animais:
            return {"animais": []}, 200
        return apresenta_animais(animais), 200
    finally:
        session.close()

@app.delete('/animal/<animal_id>', tags=[delete_tag],
            responses={"200": AnimalDelSchema, "404": ErrorSchema})
def delete_animal(path: AnimalBuscaPorIDSchema):
    """Deleta um animal específico a partir do ID informado."""
    animal_id = path.animal_id
    session = Session()

    # Busca o animal pelo ID
    try:
        animal = session.query(Animal).filter(Animal.id == animal_id).first()
        if not animal:
            return {"message": "Animal não encontrado"}, 404
        
        session.delete(animal)
        session.commit()
        return {"message": "Animal removido", "nome": animal.nome}, 200
    except Exception as e:
        session.rollback()
        return {"message": str(e)}, 400
    finally:
        session.close()

@app.put('/animal/<animal_id>/adotar', tags=[put_tag],
         responses={"200": AnimalViewSchema, "404": ErrorSchema})
def adotar_animal(path: AnimalBuscaPorIDSchema):
    """Atualiza o status de um animal para 'Adotado'."""
    session = Session()
    
    try:
        animal = session.query(Animal).filter(Animal.id == path.animal_id).first()

        if not animal:
            error_msg = "Animal não encontrado na base."
            return {"message": error_msg}, 404

        animal.status = "Adotado"
        animal.data_adocao = datetime.now()
        
        session.commit()
        return apresenta_animal(animal), 200
        
    except Exception as e:
        session.rollback()
        return {"message": "Erro ao processar adoção"}, 400
    finally:
        session.close()

if __name__ == '__main__':
    app.run(debug=True, port=5000)