import re
from typing import Annotated, Literal

from pydantic import BaseModel, Field, StringConstraints, field_validator

# Texto que ignora espaços nas pontas e não aceita ficar vazio
Texto = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]

EMAIL_VALIDO = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


# ---------- Usuários ----------


# O que o visitante manda para criar a conta (o tipo nunca vem do corpo)
class UsuarioCreate(BaseModel):
    nome: Texto
    email: str
    senha: str = Field(min_length=8)

    @field_validator("email")
    @classmethod
    def validar_email(cls, valor: str) -> str:
        valor = valor.strip().lower()
        if not EMAIL_VALIDO.match(valor):
            raise ValueError("Informe um email válido.")
        return valor


# O que a API devolve: nunca a senha nem o hash
class UsuarioRead(BaseModel):
    id: int
    nome: str
    email: str
    tipo: str


# Login em JSON
class LoginDados(BaseModel):
    email: Texto
    senha: str = Field(min_length=1)

    @field_validator("email")
    @classmethod
    def email_em_minusculas(cls, valor: str) -> str:
        return valor.lower()


# O que o usuário manda para trocar o próprio nome
class UsuarioAtualizar(BaseModel):
    nome: Texto


class CadastroResposta(BaseModel):
    mensagem: str
    usuario: UsuarioRead


class LoginResposta(BaseModel):
    mensagem: str
    access_token: str
    token_type: str
    token: str  # o mesmo valor de access_token; o front lê "dados.token"
    usuario: UsuarioRead


class UsuarioAtualizadoResposta(BaseModel):
    mensagem: str
    usuario: UsuarioRead


# ---------- Eixos e filmes ----------


# Slug: só letras minúsculas, números e hífens (ex.: "vidas-secas")
Slug = Annotated[str, Field(min_length=1, max_length=100, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")]


# O que o admin manda para cadastrar ou editar um eixo
class EixoCreate(BaseModel):
    slug: Slug
    nome: Texto
    descricao: Texto


class EixoRead(BaseModel):
    id: int
    slug: str
    nome: str
    descricao: str


# O que o admin manda para cadastrar ou editar um filme
class FilmeCreate(BaseModel):
    slug: Slug
    titulo: Texto
    ano: int | None = Field(default=None, ge=1880, le=2100)
    direcao: str | None = None
    poster: str | None = None
    sinopse: str = ""
    contexto_geografico: str = ""
    repertorio_enem: str = ""
    eixos: list[str] = []  # slugs dos eixos do filme


class FilmeRead(BaseModel):
    id: int
    slug: str
    titulo: str
    ano: int | None
    direcao: str | None
    eixos: list[str]  # slugs dos eixos, na ordem do catálogo
    poster: str | None
    sinopse: str
    contexto_geografico: str
    repertorio_enem: str


# ---------- Sugestões ----------


# O que o usuário logado manda (o autor vem do token, nunca do corpo)
class SugestaoCreate(BaseModel):
    titulo_filme: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)]
    eixo: str | None = None
    justificativa: Annotated[str, StringConstraints(strip_whitespace=True, max_length=1000)] = ""

    @field_validator("eixo")
    @classmethod
    def eixo_vazio_vira_none(cls, valor: str | None) -> str | None:
        # o front manda "" quando a pessoa escolhe "Não sei / outro"
        if valor is None:
            return None
        return valor.strip() or None


class SugestaoRead(BaseModel):
    id: int
    titulo_filme: str
    eixo: str | None
    justificativa: str
    status: str
    usuario_id: int


class SugestaoListaRead(SugestaoRead):
    usuario_nome: str


class SugestaoEnviadaResposta(BaseModel):
    mensagem: str
    sugestao: SugestaoRead


# O admin aprova ou recusa uma sugestão
class SugestaoStatus(BaseModel):
    status: Literal["pendente", "aprovada", "recusada"]
