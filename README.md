# API EVM Vôlei

API REST feita em FastAPI para gerenciar os jogadores da equipe EVM. O projeto usa PostgreSQL como banco de dados (via Docker) e tem o CRUD completo coberto por testes automatizados com Pytest.

Tecnologias: Python, FastAPI, SQLAlchemy, PostgreSQL, Docker e Pytest.

## Como rodar a aplicação

O projeto está todo containerizado. Para subir a API e o banco de dados principal, basta ter o Docker instalado e rodar o comando abaixo na raiz do repositório:

```bash
docker-compose up --build -d

Isso vai fazer o build da imagem da API e subir os containers do banco de dados.

Como rodar os testes
Os testes foram configurados para rodar localmente contra um banco de testes isolado (porta 5433), que já é provisionado pelo comando do docker-compose acima.

Antes de rodar os testes, você precisa criar um ambiente virtual e instalar as dependências locais:

Bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
Com tudo instalado e o ambiente ativado, rode:

Bash
pytest -v
Esse comando vai rodar a suíte de testes e validar se todas as operações do CRUD, status HTTP e dados do banco estão corretos.