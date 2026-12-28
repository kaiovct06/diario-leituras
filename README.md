# Diário de Leituras

API em Python/Flask para catalogar livros lidos e que se quer ler, com notas e ordenação pela data real de leitura.

## Integrantes

1. Kaio Victor de Lima Ribeiro
2. Myllena de Sales Fernandes
3. Karol Gabrielly Leal dos Santos
4. Jonas de Carvalho Duarte
5. Luiz Eduardo Bezerra Aguiar

## Como rodar

    pip install -r requirements.txt
    python app.py

O servidor fica em http://127.0.0.1:3000

## Rotas e middlewares

Todas as rotas usam os middlewares globais: CORS, leitura de JSON e log (projeto, horário, método e rota).

| Rota | Middlewares | Bloqueio |
| --- | --- | --- |
| GET /livros | verificarArquivo | 500 |
| GET /livros/:id | validarId | 400 |
| POST /livros | validarLivro, validarLeitura | 400 |
| PUT /livros/:id | validarId, validarLivro, validarLeitura | 400 |
| DELETE /livros/:id | validarId | 400 |
| POST /usuarios | validarUsuario | 400 |
| POST /login | validarLogin | 400 |

## Campos do livro

`id`, `nome`, `preco` e os campos do tema: `autor`, `status` (`lido` ou `quero_ler`), `nota` (0 a 5) e `dataLeitura` (AAAA-MM-DD).

Regra de negócio (`validarLeitura`): livro lido exige uma data de leitura que não seja futura. Livro que se quer ler não tem nota nem data.

## Prints dos testes

Ver a pasta `prints/`.
