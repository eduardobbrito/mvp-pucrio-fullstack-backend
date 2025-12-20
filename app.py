from flask import Flask, request, jsonify
from flask_cors import CORS

# Ao importar 'models', o script __init__.py é executado, 
# garantindo que o banco e as tabelas sejam criados.

from models import Session, Abrigo, Animal
from schemas.abrigo import AbrigoSchema, apresenta_abrigo, apresenta_abrigos
from schemas.animal import AnimalSchema, apresenta_animal, apresenta_animais

app = Flask(__name__)
CORS(app)

@app.route("/")
def hello():
    return "API de Pets rodando com sucesso!"

# ------------------- ROTAS DE ABRIGO -------------------

@app.route('/abrigo', methods=['POST'])
def add_abrigo():
    """
    Cria um novo abrigo.
    Retorna 201 em caso de sucesso.
    """
    
    # Pega os dados enviados no corpo da requisição
    data = request.json
    
    # Valida os dados
    try:
        abrigo_data = AbrigoSchema(**data)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    session = Session()
    
    try:
        novo_abrigo = Abrigo(
            nome=abrigo_data.nome,
            endereco=abrigo_data.endereco,
            responsavel=abrigo_data.responsavel
        )

        # Adiciona e confirma a transação (commit)
        session.add(novo_abrigo)
        session.commit()
        return jsonify(apresenta_abrigo(novo_abrigo)), 201
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 400
    finally:
        session.close()

@app.route('/abrigos', methods=['GET'])
def get_abrigos():
    """Retorna listagem de todos os abrigos."""
    session = Session()

    try:
        abrigos = session.query(Abrigo).all()
        return jsonify(apresenta_abrigos(abrigos)), 200
    finally:
        session.close()

@app.route('/abrigo', methods=['DELETE'])
def delete_abrigo():
    """Deleta um abrigo e, em cascata, seus animais."""
    abrigo_id = request.args.get('id')

    session = Session()

    try:
        abrigo = session.query(Abrigo).filter(Abrigo.id == abrigo_id).first()
        if not abrigo:
            return jsonify({"error": "Abrigo não encontrado"}), 404
        
        session.delete(abrigo)
        session.commit()
        return jsonify({"message": "Abrigo removido com sucesso!"}), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 400
    finally:
        session.close()

@app.route('/abrigo/<int:abrigo_id>', methods=['GET'])
def get_abrigo(abrigo_id):
    """Busca um abrigo específico pelo ID."""
    session = Session()

    try:
        abrigo = session.query(Abrigo).filter(Abrigo.id == abrigo_id).first()

        if not abrigo:
            return jsonify({"error": "Abrigo não encontrado"}), 404
        
        return jsonify(apresenta_abrigo(abrigo)), 200
    finally:
        session.close()

# ------------------- ROTAS DE ANIMAL -------------------

@app.route('/animal', methods=['POST'])
def add_animal():
    """
    Cria um novo animal vinculado a um abrigo.
    Retorna 201 em caso de sucesso.
    """
    data = request.json

    try:
        animal_data = AnimalSchema(**data)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    session = Session()

    # Verifica se o abrigo existe antes de adicionar o animal
    try:
        abrigo = session.query(Abrigo).filter(Abrigo.id == animal_data.abrigo_id).first()
        if not abrigo:
            return jsonify({"error": "Abrigo informado não existe"}), 400

        novo_animal = Animal(
            nome=animal_data.nome,
            especie=animal_data.especie,
            idade=animal_data.idade,
            porte=animal_data.porte,
            foto=animal_data.foto,
            abrigo_id=animal_data.abrigo_id
        )

        session.add(novo_animal)
        session.commit()
        return jsonify(apresenta_animal(novo_animal)), 201
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 400
    finally:
        session.close()

@app.route('/animais', methods=['GET'])
def get_animais():
    """Retorna listagem de todos os animais."""
    session = Session()

    try:
        animais = session.query(Animal).all()
        return jsonify(apresenta_animais(animais)), 200
    finally:
        session.close()

@app.route('/animal', methods=['DELETE'])
def delete_animal():
    """Deleta um animal específico."""
    animal_id = request.args.get('id')

    session = Session()

    # Busca o animal pelo ID
    try:
        animal = session.query(Animal).filter(Animal.id == animal_id).first()
        if not animal:
            return jsonify({"error": "Animal não encontrado"}), 404
        
        session.delete(animal)
        session.commit()
        return jsonify({"message": "Animal removido com sucesso!"}), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 400
    finally:
        session.close()

if __name__ == '__main__':
    app.run(debug=True, port=5000)