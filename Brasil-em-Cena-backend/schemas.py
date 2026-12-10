import re
from typing import Annotated, Literal

from pydantic import BaseModel, Field, StringConstraints, field_validator

# Texto que ignora espaços nas pontas e não aceita ficar vazio
Texto = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]

EMAIL_VALIDO = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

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


class UsuarioRead(BaseModel):
    id: int
    nome: str
    email: str
    tipo: str


class LoginDados(BaseModel):
    email: Texto
    senha: str = Field(min_length=1)

    @field_validator("email")
    @classmethod
    def email_em_minusculas(cls, valor: str) -> str:
        return valor.lower()


class UsuarioAtualizar(BaseModel):
    nome: Texto


class CadastroResposta(BaseModel):
    mensagem: str
    usuario: UsuarioRead


class LoginResposta(BaseModel):
    mensagem: str
    access_token: str
    token_type: str
    token: str  
    usuario: UsuarioRead


class UsuarioAtualizadoResposta(BaseModel):
    mensagem: str
    usuario: UsuarioRead

Slug = Annotated[str, Field(min_length=1, max_length=100, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")]


class EixoCreate(BaseModel):
    slug: Slug
    nome: Texto
    descricao: Texto


class EixoRead(BaseModel):
    id: int
    slug: str
    nome: str
    descricao: str


class FilmeCreate(BaseModel):
    slug: Slug
    titulo: Texto
    ano: int | None = Field(default=None, ge=1880, le=2100)
    direcao: str | None = None
    poster: str | None = None
    sinopse: str = ""
    contexto_geografico: str = ""
    repertorio_enem: str = ""
    eixos: list[str] = [] 


class FilmeRead(BaseModel):
    id: int
    slug: str
    titulo: str
    ano: int | None
    direcao: str | None
    eixos: list[str]  
    poster: str | None
    sinopse: str
    contexto_geografico: str
    repertorio_enem: str


class SugestaoCreate(BaseModel):
    titulo_filme: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)]
    eixo: str | None = None
    justificativa: Annotated[str, StringConstraints(strip_whitespace=True, max_length=1000)] = ""

    @field_validator("eixo")
    @classmethod
    def eixo_vazio_vira_none(cls, valor: str | None) -> str | None:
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


class SugestaoStatus(BaseModel):
    status: Literal["pendente", "aprovada", "recusada"]
