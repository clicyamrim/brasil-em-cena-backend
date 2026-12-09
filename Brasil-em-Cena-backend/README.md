# Brasil em Cena: backend

API em **Python com FastAPI**, rodando no **Uvicorn**, com banco **SQLite** (SQL puro com `sqlite3`), senhas com **bcrypt** e login com **JWT**.

## 1. Como rodar

Abra o terminal **na pasta do repositório** (a que tem o `main.py`) e rode:

```bash
python -m venv venv
venv\Scripts\activate            # no Linux ou Mac: source venv/bin/activate
pip install -r requirements.txt
python seed.py
uvicorn main:app --reload
```

Abra http://127.0.0.1:8000/docs no navegador. Todas as rotas aparecem lá e dá para testar por ali.

O `.env` é opcional: sem ele o projeto roda com valores padrão. Para criar o seu, copie o `.env.example` para `.env` e troque o `SECRET_KEY`.

O `seed.py` apaga o `brasil_em_cena.db`, recria as tabelas e insere os 5 eixos, os 11 filmes e dois usuários de teste (senha `senha123` nos dois):

| E-mail | Tipo |
|---|---|
| `admin@exemplo.com` | admin (vê todas as sugestões) |
| `maria@exemplo.com` | usuário comum (vê só as próprias sugestões) |

## 2. Arquivos

| Arquivo | O que faz |
|---|---|
| `main.py` | Cria o app, o CORS, a mensagem de erro em português e liga os routers |
| `database.py` | `conectar()`, `criar_tabelas()` e `get_db()` |
| `seguranca.py` | `gerar_hash`, `verificar_senha`, `criar_token`, `get_usuario_atual` (login) e `get_admin_atual` (login + admin) |
| `schemas.py` | Os modelos do Pydantic (o que entra e o que sai da API) |
| `erros.py` | Transforma erros de validação em frases em português |
| `dados_catalogo.py` | Os 5 eixos e os 11 filmes, e a função que grava no banco |
| `routers/` | As rotas: `auth`, `usuarios`, `eixos`, `filmes` e `sugestoes` |
| `seed.py` | Recria o banco com os dados de exemplo |

## 3. Rotas

| Método e rota | Acesso | Respostas |
|---|---|---|
| `GET /` | público | 200 |
| `POST /api/auth/cadastro` | público | 201, 409 (e-mail repetido), 422 (dados inválidos) |
| `POST /api/auth/login` | público | 200, 401 (e-mail ou senha incorretos) |
| `GET /api/usuarios/me` | login | 200, 401 |
| `PATCH /api/usuarios/me` | login | 200, 401, 422 |
| `GET /api/eixos` | público | 200 |
| `GET /api/eixos/{slug}` | público | 200, 404 |
| `POST /api/eixos` | admin | 201, 401, 403, 409 (slug repetido), 422 |
| `PUT /api/eixos/{slug}` | admin | 200, 401, 403, 404, 409, 422 |
| `DELETE /api/eixos/{slug}` | admin | 204, 401, 403, 404 |
| `GET /api/filmes?q=&eixo=` | público | 200 |
| `GET /api/filmes/{slug}` | público | 200, 404 |
| `POST /api/filmes` | admin | 201, 400 (eixo que não existe), 401, 403, 409 (slug repetido), 422 |
| `PUT /api/filmes/{slug}` | admin | 200, 400, 401, 403, 404, 409, 422 |
| `DELETE /api/filmes/{slug}` | admin | 204, 401, 403, 404 |
| `POST /api/sugestoes` | login | 201, 400 (eixo inválido), 401, 422 |
| `GET /api/sugestoes` | login | 200, 401 (o admin vê todas, o usuário comum vê as próprias) |
| `GET /api/sugestoes/{id}` | login + autor (ou admin) | 200, 401, 403, 404 |
| `PUT /api/sugestoes/{id}` | login + autor | 200, 400, 401, 403, 404, 422 |
| `PATCH /api/sugestoes/{id}/status` | admin | 200 (pendente, aprovada ou recusada), 401, 403, 404, 422 |
| `DELETE /api/sugestoes/{id}` | login + autor (ou admin) | 204, 401, 403, 404 |

Regras:

- O e-mail é único e a senha tem no mínimo 8 caracteres.
- A senha é guardada só como hash (`gerar_hash`).
- O login dá a mesma mensagem para e-mail inexistente e para senha errada.
- O token expira em 60 minutos (`EXPIRA_MINUTOS`).
- O autor da sugestão e o `id` do usuário vêm **do token**, nunca do corpo da requisição.
- O tipo `admin` só pode ser definido no banco; o cadastro sempre cria `usuario`.
- **401** é sem token (ou token inválido ou expirado). **403** é logado, mas sem permissão: não é admin, ou a sugestão é de outra pessoa.
- Só o autor edita a própria sugestão. O autor ou o admin apaga. Só o admin muda o status.
- O slug de filmes e eixos usa só letras minúsculas, números e hífens (`vidas-secas`) e não pode se repetir.
- Apagar um filme apaga também a ligação dele com os eixos. Apagar um eixo tira o eixo dos filmes e deixa as sugestões dele sem eixo. Trocar o slug de um eixo atualiza os filmes e as sugestões.
- O site atual só usa as rotas de leitura, o cadastro, o login e o envio de sugestão. As demais ficam disponíveis no `/docs` e ainda não têm tela no front.

## 4. Testando no `/docs` com login

1. Rode `POST /api/auth/login` com um dos e-mails acima e a senha `senha123`.
2. Copie o valor de `access_token` da resposta (sem as aspas).
3. Clique no botão **Authorize** (o cadeado), no alto da página.
4. Cole o token e clique em **Authorize**.

Agora as rotas que pedem login funcionam.

## 5. Variáveis de ambiente

| Variável | Para que serve | Padrão |
|---|---|---|
| `SECRET_KEY` | Chave que assina o token (ao publicar, use um texto longo e aleatório) | `troque-esta-chave` |
| `EXPIRA_MINUTOS` | Validade do token | `60` |
| `ORIGENS_CORS` | Endereços do site que podem chamar a API, separados por vírgula | `http://localhost:5173` |

Se o site for publicado, acrescente a URL dele em `ORIGENS_CORS`, por exemplo `http://localhost:5173,https://seu-site.exemplo.com`. Sem isso o navegador bloqueia as chamadas.

## 6. Se for publicar a API

Em qualquer hospedagem, o essencial é:

| Item | Valor |
|---|---|
| Instalar | `pip install -r requirements.txt` |
| Iniciar | `uvicorn main:app --host 0.0.0.0 --port $PORT` (use a porta que a hospedagem indicar) |
| Variáveis | `SECRET_KEY` (texto longo e aleatório) e `ORIGENS_CORS` (a URL do site) |

O `main.py` está na raiz do repositório. Atenção: o Node usava `JWT_SECRET`; o Python usa `SECRET_KEY`.

Se a hospedagem apagar o `brasil_em_cena.db` a cada reinício, o `main.py` recria o catálogo (eixos e filmes) sozinho quando o banco está vazio. **Usuários e sugestões não voltam**: quem tinha conta precisa se cadastrar de novo.

## 7. Erros comuns

| Sintoma | Causa provável |
|---|---|
| `Could not import module "main"` | O `uvicorn` está rodando fora da pasta do projeto (a que tem o `main.py`) |
| `no such column` ou `has no column named` | Você mudou um `CREATE TABLE` e não apagou o `.db`. Apague e rode `python seed.py` |
| Não consegue apagar o `.db` no Windows | O `uvicorn` ainda está aberto. Pare com Ctrl+C antes |
| O site não carrega os filmes | A API não está rodando (suba com `uvicorn main:app --reload`) |
| Erro de CORS no navegador | O endereço do site não está em `ORIGENS_CORS` |

## 8. O que mudou em relação à versão em Node

- Express, `better-sqlite3`, `bcryptjs` e `jsonwebtoken` deram lugar a FastAPI, `sqlite3`, `bcrypt` e `pyjwt`.
- Os eixos e os filmes saíram de listas dentro do `server.js` e passaram para o banco.
- Os textos de contextualização e de repertório do ENEM ficam na tabela `filmes` (antes estavam em `filme_eixos`), porque a API e o site usam um texto por filme.
- As rotas, os caminhos (`/api/...`) e o formato das respostas continuam os mesmos, então o front funciona sem alterações. Os erros também continuam no campo `erro`.
- A documentação do Swagger agora é automática, em `/docs`.
