from flask import Flask, request, jsonify
from flask_cors import CORS
from models import Session, Abrigo, Animal
from schemas.abrigo import AbrigoSchema, apresenta_abrigo, apresenta_abrigos
from schemas.animal import AnimalSchema, apresenta_animal, apresenta_animais

# Ao importar 'models', o script __init__.py é executado, 
# garantindo que o banco e as tabelas sejam criados.

app = Flask(__name__)
CORS(app)

@app.route("/")
def hello():
    return "API de Pets rodando com sucesso!"

# ------------------- ROTAS DE ABRIGO -------------------

@app.route('/abrigo', methods=['POST'])
def add_abrigo():
    # Pega os dados enviados no corpo da requisição
    data = request.json
    
    # Valida os dados usando o Pydantic
    try:
        abrigo_data = AbrigoSchema(**data)
    except ValueError as e:
        # Se falhar aqui, retorna erro imediatamente e nem abre conexão
        return jsonify({"error": str(e)}), 400

    # Cria a sessão com o banco apenas se a validação passou
    session = Session()
    
    try:
        # Cria o objeto Abrigo (Model)
        novo_abrigo = Abrigo(
            nome=abrigo_data.nome,
            endereco=abrigo_data.endereco,
            responsavel=abrigo_data.responsavel
        )
        
        # Adiciona e confirma a transação (commit)
        session.add(novo_abrigo)
        session.commit()
        
        return jsonify(apresenta_abrigo(novo_abrigo)), 200
        
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 400
    finally:
        session.close()

@app.route('/abrigos', methods=['GET'])
def get_abrigos():
    session = Session()
    try:
        # Busca todos os registros da tabela Abrigo
        abrigos = session.query(Abrigo).all()

        # Retorna a lista formatada {"abrigos": [...]}
        return jsonify(apresenta_abrigos(abrigos)), 200
    finally:
        session.close()

@app.route('/abrigo', methods=['DELETE'])
def delete_abrigo():
    # Pega o ID do abrigo que será deletado dos parâmetros da URL
    abrigo_id = request.args.get('id')

    session = Session()
    try:
        # Busca o abrigo pelo ID
        abrigo = session.query(Abrigo).filter(Abrigo.id == abrigo_id).first()
        
        if not abrigo:
            return jsonify({"error": "Abrigo não encontrado"}), 404
        
        # Deleta e confirma (commit)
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
    session = Session()
    try:
        # Busca um abrigo específico pelo ID
        abrigo = session.query(Abrigo).filter(Abrigo.id == abrigo_id).first()

        if not abrigo:
            return jsonify({"error": "Abrigo não encontrado"}), 404
        return jsonify(apresenta_abrigo(abrigo)), 200
    finally:
        session.close()

# ------------------- ROTAS DE ANIMAL -------------------

@app.route('/animal', methods=['POST'])
def add_animal():
    data = request.json
    try:
        # Valida dados de entrada
        animal_data = AnimalSchema(**data)
        session = Session()
        
        # Verifica se o abrigo existe antes de adicionar o animal
        abrigo = session.query(Abrigo).filter(Abrigo.id == animal_data.abrigo_id).first()
        if not abrigo:
            return jsonify({"error": "Abrigo informado não existe"}), 400

        # Adiciona o novo animal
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
        return jsonify(apresenta_animal(novo_animal)), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 400
    finally:
        session.close()

@app.route('/animais', methods=['GET'])
def get_animais():
    session = Session()
    try:
        # Busca todos os registros da tabela Animal
        animais = session.query(Animal).all()
        return jsonify(apresenta_animais(animais)), 200
    finally:
        session.close()

@app.route('/animal', methods=['DELETE'])
def delete_animal():
    # Pega o ID do animal que será deletado dos parâmetros da URL
    animal_id = request.args.get('id')
    session = Session()
    try:
        # Busca o animal pelo ID
        animal = session.query(Animal).filter(Animal.id == animal_id).first()
        if not animal:
            return jsonify({"error": "Animal não encontrado"}), 404
        # Deleta e confirma (commit)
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