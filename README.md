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
