
## O que foi feito

Criei uma classe chamada `MongoCRUD` (no arquivo `crud.py`) que faz as operações básicas no banco: inserir, buscar, atualizar e apagar.

No `main.py` tem um exemplo rodando essas   operações na prática, mostrando passo a passo o que acontece no banco.

Também adicionei um `docker-compose.yml` para quem quiser rodar o MongoDB   rapidinho usando Docker.

O arquivo `.env.example` guarda as configurações de conexão.  É só copiar ele para `.env` e ajustar se precisar.

As dependências estão listadas no `requirements.txt`.

---

## Como rodar

Clone o repositório e entre na pasta do projeto.

Se quiser subir o Mongo com Docker:

```bash
docker compose up -d
Depois copie o .env.example para .env:

bash
Copiar código
cp .env.example .env
Instale as dependências:

bash
Copiar código
pip install -r requirements.txt
Por fim, execute o script principal:

bash
Copiar código
python main.py
