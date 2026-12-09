import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from dados_catalogo import popular_catalogo_se_vazio
from database import criar_tabelas
from erros import mensagem_do_erro
from routers import auth, eixos, filmes, sugestoes, usuarios

load_dotenv()

app = FastAPI(title="Brasil em Cena")

origens = os.getenv("ORIGENS_CORS", "http://localhost:5173").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origem.strip() for origem in origens],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

criar_tabelas()
popular_catalogo_se_vazio()  # se o banco estiver vazio, recria os eixos e os filmes


# O front lê o campo "erro" da resposta. O "detail" continua existindo para o /docs.
@app.exception_handler(StarletteHTTPException)
async def tratar_erro_http(request, exc: StarletteHTTPException):
    mensagem = exc.detail
    if exc.status_code == 404 and exc.detail == "Not Found":
        mensagem = "Rota não encontrada."
    return JSONResponse(
        status_code=exc.status_code,
        content={"erro": mensagem, "detail": mensagem},
        headers=getattr(exc, "headers", None),
    )


@app.exception_handler(RequestValidationError)
async def tratar_erro_validacao(request, exc: RequestValidationError):
    mensagens = [mensagem_do_erro(erro) for erro in exc.errors()]
    return JSONResponse(
        status_code=422,
        content={"erro": mensagens[0] if mensagens else "Dados inválidos.", "detail": mensagens},
    )


@app.get("/")
def raiz():
    return {"api": "Brasil em Cena", "status": "ok"}


app.include_router(auth.router)
app.include_router(usuarios.router)
app.include_router(eixos.router)
app.include_router(filmes.router)
app.include_router(sugestoes.router)
