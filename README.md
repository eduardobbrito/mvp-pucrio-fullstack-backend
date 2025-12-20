# MVP Full Stack - Back-end: Gestão de Animais e Abrigos

Este projeto compõe o back-end do MVP da Pós-Graduação em Engenharia de Software
(PUC-Rio). Trata-se de uma _API REST_ para gerenciar abrigos e animais
disponíveis para adoção. Este repositório deve ser utilizado em conjunto com o
[projeto Front-end](https://github.com/eduardobbrito/mvp-pucrio-fullstack-frontend).

## 🏛 Arquitetura e Decisões de Projeto

A aplicação segue uma arquitetura baseada em **camadas** e **microsserviços**
simplificados, respeitando os princípios do **REST** e **SOLID**.

O projeto já inclui um banco de dados SQLite populado para facilitar os testes.
Caso prefira iniciar do zero, basta deletar o arquivo database.db e reiniciar a
aplicação.

### 1. Organização do Código (Separation of Concerns)

Para garantir a manutenibilidade e escalabilidade (restrições-chave da Web
segundo Roy Fielding), o código foi dividido em:

- **Models (`/models`):** Responsável apenas pela estrutura do banco de dados
  (ORM com SQLAlchemy). Segue o padrão de Mapeamento Objeto-Relacional.
- **Schemas (`/schemas`):** Responsável pela validação de entrada e formatação
  de saída (Serialização com Pydantic). Isso garante que o modelo de banco de
  dados não seja exposto diretamente, seguindo o Princípio da Responsabilidade
  Única (SRP).
- **Rotas (`app.py`):** Atua como o _Controller_ no padrão MVC, recebendo
  requisições HTTP, processando através dos Models e retornando via Schemas.

### 2. Tecnologias Utilizadas

- **Python 3 & Flask:** Escolhidos conforme orientação da disciplina.
- **SQLAlchemy:** ORM para abstração do banco de dados.
- **SQLite:** Banco de dados relacional.
- **Pydantic:** Para validação de dados de entrada e definição de contratos de
  interface.

### 3. Funcionalidades (Rotas)

O sistema implementa o ciclo CRUD completo e vai além do mínimo de 4 rotas
exigido:

- `POST /abrigo`: Cadastra um novo abrigo (Status 201).
- `GET /abrigos`: Lista todos os abrigos.
- `GET /abrigo/<id>`: Busca detalhes de um abrigo específico.
- `DELETE /abrigo`: Remove um abrigo e, em cascata, todos os animais associados.
- `POST /animal`: Cadastra um animal vinculado a um abrigo (Foreign Key).
- `GET /animais`: Lista todos os animais disponíveis.
- `DELETE /animal`: Remove um animal do sistema.

## 🚀 Como Executar

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
2. Execute a API:
   ```bash
   python3 app.py
   ```
3. Acesse a documentação Swagger em: http://127.0.0.1:5000/

> OBS: Ao executar a API diretamente como um script Python, temos controle
> explícito da execução do servidor Flask com as configurações exatas de `debug`
> e `port` definidas no arquivo `app.py`.

### 4. Passo a passo para validação e teste manual

1. Criar Abrigo (Deve retornar HTTP 201) curl -X POST
   http://127.0.0.1:5000/abrigo -H "Content-Type: application/json" -d '{"nome":
   "Abrigo Teste Cascade", "endereco": "Rua X", "responsavel": "Ana"}'

2. Criar Animal vinculado (Supondo ID do abrigo criado acima seja 1) curl -X
   POST http://127.0.0.1:5000/animal -H "Content-Type: application/json" -d
   '{"nome": "Rex Cascade", "abrigo_id": 1, "especie": "Cão", "idade": 5}'

3. Verificar se Animal existe curl -X GET http://127.0.0.1:5000/animais

4. Deletar o ABRIGO (Isso deve deletar o animal automaticamente) curl -X DELETE
   "http://127.0.0.1:5000/abrigo?id=1"

5. Verificar se o Animal sumiu (A lista deve vir vazia ou sem o Rex) curl -X GET
   http://127.0.0.1:5000/animais

## To-Do

1. Paginação.
2. Dockerfile
