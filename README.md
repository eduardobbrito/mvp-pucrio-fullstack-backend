# mvp-pucrio-fullstack-backend

## Passo 1 - modelo de pastas para models, schemas e database

### Criação das classes abrigo e animal

OBS: Testado através do terminal

```
backend on  main [!?] 
➜ python3                 
Python 3.12.4 (main, Jun  6 2024, 18:26:44) [Clang 15.0.0 (clang-1500.3.9.4)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
Cmd click to launch VS Code Native REPL
>>> from models.abrigo import Abrigo
>>> from models.animal import Animal
>>> 
>>> meu_abrigo = Abrigo(nome="Abrigo da Esperança", endereco="Rua dos Bobos, 0")
>>> 
>>> meu_pet = Animal(nome="Totó", especie="Cachorro", abrigo=meu_abrigo)
>>> 
>>> print(meu_abrigo)
Abrigo(id=None, nome=Abrigo da Esperança)
>>> 
>>> print(meu_pet)
Animal(id=None, nome=Totó, cadastro=None)
>>> 
>>> print(meu_pet.abrigo.nome)
Abrigo da Esperança
>>> 
>>> exit()
```

### Passo 2 - schemas e funções

OBS: Testado através do terminal usando comandos `curl`. CRUD completo.

```
backend on  main [!?] 
➜ curl -X POST http://127.0.0.1:5000/abrigo \
  -H "Content-Type: application/json" \
  -d '{"nome": "Abrigo Feliz", "endereco": "Rua A, 100", "responsavel": "João"}'
{
  "endereco": "Rua A, 100",
  "id": 2,
  "nome": "Abrigo Feliz",
  "responsavel": "Jo\u00e3o"
}

backend on  main [!?] 
➜ curl -X POST http://127.0.0.1:5000/animal \
  -H "Content-Type: application/json" \
  -d '{"nome": "Totó", "especie": "Cachorro", "idade": 3, "porte": "Pequeno", "abrigo_id": 1}'

{
  "abrigo_id": 1,
  "especie": "Cachorro",
  "foto": "https://via.placeholder.com/150",
  "id": 1,
  "idade": 3,
  "nome": "Tot\u00f3",
  "porte": "Pequeno",
  "status": "Dispon\u00edvel"
}

backend on  main [!?] 
➜ curl -X GET http://127.0.0.1:5000/abrigos

{
  "abrigos": [
    {
      "endereco": "Rua dos Animais, 100",
      "id": 1,
      "nome": "Abrigo S\u00e3o Francisco",
      "responsavel": "Carlos"
    },
    {
      "endereco": "Rua A, 100",
      "id": 2,
      "nome": "Abrigo Feliz",
      "responsavel": "Jo\u00e3o"
    }
  ]
}

backend on  main [!?] 
➜ curl -X GET http://127.0.0.1:5000/animais

{
  "animais": [
    {
      "abrigo_id": 1,
      "especie": "Cachorro",
      "foto": "https://via.placeholder.com/150",
      "id": 1,
      "idade": 3,
      "nome": "Tot\u00f3",
      "porte": "Pequeno",
      "status": "Dispon\u00edvel"
    }
  ]
}

backend on  main [!?] 
➜ curl -X GET http://127.0.0.1:5000/abrigo/1

{
  "endereco": "Rua dos Animais, 100",
  "id": 1,
  "nome": "Abrigo S\u00e3o Francisco",
  "responsavel": "Carlos"
}

backend on  main [!?] 
➜ curl -X DELETE "http://127.0.0.1:5000/animal?id=1"

{
  "message": "Animal removido com sucesso!"
}

backend on  main [!?] 
➜ curl -X GET http://127.0.0.1:5000/animais         

{
  "animais": []
}

backend on  main [!?] 
➜ curl -X DELETE "http://127.0.0.1:5000/abrigo?id=1"

{
  "message": "Abrigo removido com sucesso!"
}

backend on  main [!?] 
➜ curl -X GET http://127.0.0.1:5000/abrigo/1        

{
  "error": "Abrigo n\u00e3o encontrado"
}

backend on  main [!?] 
➜ curl -X GET http://127.0.0.1:5000/abrigos 
{
  "abrigos": [
    {
      "endereco": "Rua A, 100",
      "id": 2,
      "nome": "Abrigo Feliz",
      "responsavel": "Jo\u00e3o"
    }
  ]
}

backend on  main [!?] 
➜ curl -X POST http://127.0.0.1:5000/animal \
  -H "Content-Type: application/json" \
  -d '{"nome": "Totó", "especie": "Cachorro", "idade": 3, "porte": "Pequeno", "abrigo_id": 1}'

{
  "error": "Abrigo informado n\u00e3o existe"
}

backend on  main [!?] 
➜ curl -X POST http://127.0.0.1:5000/animal \
  -H "Content-Type: application/json" \
  -d '{"nome": "Totó", "especie": "Cachorro", "idade": 3, "porte": "Pequeno", "abrigo_id": 2}'

{
  "abrigo_id": 2,
  "especie": "Cachorro",
  "foto": "https://via.placeholder.com/150",
  "id": 1,
  "idade": 3,
  "nome": "Tot\u00f3",
  "porte": "Pequeno",
  "status": "Dispon\u00edvel"
}

backend on  main [!?] 
➜ curl -X DELETE "http://127.0.0.1:5000/abrigo?id=2"
{
  "message": "Abrigo removido com sucesso!"
}

backend on  main [!?] 
➜ curl -X GET http://127.0.0.1:5000/animais         
{
  "animais": []
}
```
