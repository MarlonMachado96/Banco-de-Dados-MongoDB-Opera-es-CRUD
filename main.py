import os
from dotenv import load_dotenv
from crud import MongoCRUD

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "atividade_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "produtos")

def mostrar(titulo: str, dados):
    print(f"\n>>> {titulo}")
    if isinstance(dados, list):
        for i, d in enumerate(dados, 1):
            print(f"{i}. {d}")
    else:
        print(dados)

def executar_demo():
    db = MongoCRUD(MONGODB_URI, DB_NAME, COLLECTION_NAME)

    db.drop_collection()
    print("Coleção apagada, começando do zero...")

    produto = {
        "nome": "Camiseta",
        "preco": 49.90,
        "quantidade": 10,
        "categoria": "Vestuário"
    }
    id_inserido = db.create_one(produto)
    mostrar("Produto inserido (id gerado)", id_inserido)

    varios_produtos = [
        {"nome": "Caneca", "preco": 19.90, "quantidade": 30, "categoria": "Casa"},
        {"nome": "Caderno", "preco": 9.90, "quantidade": 100, "categoria": "Papelaria"},
    ]
    ids = db.create_many(varios_produtos)
    mostrar("Mais produtos inseridos", ids)

    todos = db.read_many()
    mostrar("Produtos que estão no banco agora", todos)

    filtro = {"nome": "Camiseta"}
    item = db.read_one(filtro)
    mostrar("Buscando apenas a camiseta", item)

    atualizados = db.update_one({"nome": "Camiseta"}, {"preco": 39.90, "quantidade": 15})
    mostrar("Camiseta atualizada (preço e quantidade)", atualizados)
    mostrar("Camiseta depois da atualização", db.read_one({"nome": "Camiseta"}))

    removido = db.delete_one({"nome": "Caneca"})
    mostrar("Caneca removida", removido)
    mostrar("O que restou depois de remover a caneca", db.read_many())

    removidos_papelaria = db.delete_many({"categoria": "Papelaria"})
    mostrar("Produtos de papelaria removidos", removidos_papelaria)
    mostrar("Banco final", db.read_many())

if __name__ == "__main__":
    executar_demo()
