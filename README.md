#  Chosen Store API

API RESTful desenvolvida para gerenciamento de estoque e catálogo de produtos, permitindo realizar operações completas de CRUD (Criação, Leitura, Atualização e Exclusão) integradas a um banco de dados relacional MySQL.

## Tecnologias Utilizadas

* **Python 3.11+**
* **FastAPI** — Framework web moderno e de alta performance para construção de APIs.
* **Uvicorn** — Servidor ASGI responsável por executar a aplicação.
* **SQLAlchemy** — ORM utilizado para mapeamento objeto-relacional e comunicação com o banco de dados.
* **PyMySQL** — Driver de conexão entre o Python e o MySQL.
* **Pydantic** — Validação e serialização de dados (Schemas).
* **MySQL** — Sistema de gerenciamento de banco de dados relacional.

##  Estrutura do Projeto

O projeto segue uma arquitetura organizada separando responsabilidades:

```text
├── database.py   # Configuração da conexão e sessão com o banco de dados MySQL
├── models.py     # Modelos das tabelas do banco de dados (SQLAlchemy)
├── schemas.py    # Esquemas de validação de entrada e saída de dados (Pydantic)
└── main.py       # Definição das rotas e regras de negócio da API
