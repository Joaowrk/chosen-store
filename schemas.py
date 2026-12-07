
# Responsável por validação das classes
from pydantic import BaseModel


class ProdutoBase(BaseModel):
    nome : str
    preco : float
# herda do 'ProdutoBase' e será usado para o utilizador enviar um POST para criar um produto
class ProdutoCreate(ProdutoBase):
    pass  # O "pass" significa que por enquanto ele usa exatamente os mesmos campos da base


# Esquema de resposta que a API vai devolver para o cliente após o produto ser criado ou consultado
class ProdutoResponse(ProdutoBase):
    id : int

    class Config:
        from_attributes = True # Traduz os atributos do objeto e o pydantic converte a linguagem em JSON