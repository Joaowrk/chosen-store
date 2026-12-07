# Importar ferramentas SQLAlchemy 
from sqlalchemy import Column, Float, Integer, String
from database import Base


# Classe herdeira do "Base"
class ProdutoModel(Base):
    __tablename__ = "produtos"
    id = Column(Integer, primary_key= True, index= True, autoincrement= True)
    nome = Column(String(100), nullable= False)
    preco = Column(Float, nullable= False)