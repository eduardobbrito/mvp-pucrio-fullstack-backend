from flask import Flask, request, jsonify
from flask_cors import CORS
from models import Session, Abrigo
from schemas.abrigo import AbrigoSchema

# Ao importar 'models', o script __init__.py é executado, 
# garantindo que o banco e as tabelas sejam criados.
from models import *

app = Flask(__name__)
CORS(app)

@app.route("/")
def hello():
    return "API de Pets rodando com sucesso!"

@app.route('/abrigo', methods=['POST'])
def add_abrigo():
    # Pega os dados enviados no corpo da requisição
    data = request.json
    
    # Valida os dados usando o Pydantic
    try:
        abrigo_data = AbrigoSchema(**data)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    # Cria a sessão com o banco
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
        
        return jsonify({"message": "Abrigo cadastrado!", "id": novo_abrigo.id}), 200
        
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
        
        # Converte a lista de objetos para uma lista de dicionários
        result = []
        for abrigo in abrigos:
            result.append({
                "id": abrigo.id,
                "nome": abrigo.nome,
                "endereco": abrigo.endereco,
                "responsavel": abrigo.responsavel
            })
            
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 400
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
        
        return jsonify({
            "id": abrigo.id,
            "nome": abrigo.nome,
            "endereco": abrigo.endereco,
            "responsavel": abrigo.responsavel
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    finally:
        session.close()

if __name__ == '__main__':
    app.run(debug=True, port=5000)