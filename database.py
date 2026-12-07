
# PONTE ENTRE MEU CÓDIGO PYTHON E O BD MYSQL (CHOSEN_STORE)

# A ferramenta que sabe gerar a conexão física com o banco de dados.
from sqlalchemy import create_engine

# A ferramenta que permite transformar classes normais do Python em tabelas do banco de dados (o mapeamento objeto-relacional).
from sqlalchemy.ext.declarative import declarative_base

# A ferramenta que gerencia as sessões de transação (abrir conexão, salvar dados, fechar conexão).
from sqlalchemy.orm import sessionmaker

# link de acesso ao MySQL
SQLALCHEMY_DATABASE_URL = (

    "mysql+pymysql://root:Jo%40o3657@localhost:3306/chosen_store"
)

# O engine passa a se conectar ao MySQL
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Fábrica de sessões
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


Base = declarative_base()
