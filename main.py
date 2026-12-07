from database import SessionLocal, engine
from fastapi import Depends, FastAPI, HTTPException
import models
import schemas
from sqlalchemy.orm import Session

models.Base.metadata.create_all(bind = engine)


app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/produtos/", response_model=schemas.ProdutoResponse)
def criar_produto(produto: schemas.ProdutoCreate, db: Session = Depends(get_db)):
    #converte o schema da entrada (pydantic) num modelo o banco (SQLAlchemy)
    db_produto = models.ProdutoModel (
        nome=produto.nome, preco=produto.preco

    )

    db.add(db_produto)
    db.commit()
    db.refresh(db_produto)

    return db_produto

@app.get("/produtos/", response_model=list[schemas.ProdutoResponse])
def listar_produto(db: Session = Depends(get_db)):
    produtos = db.query(models.ProdutoModel).all()
    return produtos

@app.delete("/produtos/{produto_id}")
def deletar_produto(produto_id: int, db: Session = Depends(get_db)):
    db_produto = (
        db.query(models.ProdutoModel)
        .filter(models.ProdutoModel.id == produto_id)
        .first()
    )

    if not  db_produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    db.delete(db_produto)
    db.commit()

    return {"mensagem": "Produto apagado com sucesso"}


@app.put("/produtos/{produto_id}", response_model= schemas.ProdutoResponse)
def atualizar_produto(produto_id: int, produto_atualizado: schemas.ProdutoCreate, db: Session = Depends(get_db)):
    # procura o produto no banco pelo ID
    db_produto = db.query(models.ProdutoModel).filter(models.ProdutoModel.id == produto_id).first()

    # se não encontrar, dispara um erro 404
    if not db_produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado para atualização.")

    # atualiza os campos com os novos valores enviados pelo cliente
    db_produto.nome = produto_atualizado.nome
    db_produto.preco = produto_atualizado.preco

    # salva as alterações no MySQL
    db.commit()
    db.refresh(db_produto)

    return db_produto

@app.get("/produtos/{produto_id}", response_model= schemas.ProdutoResponse)
def buscar_produto_por_id(produto_id: int, db: Session = Depends(get_db)):
    produto = db.query(models.ProdutoModel).filter(models.ProdutoModel.id == produto_id).first()

    if not produto_id:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    return produto 