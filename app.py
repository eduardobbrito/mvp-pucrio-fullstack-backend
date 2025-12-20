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

if __name__ == '__main__':
    app.run(debug=True, port=5000)