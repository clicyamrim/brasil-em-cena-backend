from sqlite3 import Connection

from fastapi import APIRouter, Depends

from database import get_db
from schemas import UsuarioAtualizadoResposta, UsuarioAtualizar, UsuarioRead
from seguranca import get_usuario_atual

router = APIRouter(prefix="/api/usuarios", tags=["usuarios"])


@router.get("/me", response_model=UsuarioRead)
def meus_dados(usuario: dict = Depends(get_usuario_atual)):
    return usuario


@router.patch("/me", response_model=UsuarioAtualizadoResposta)
def atualizar_meus_dados(
    dados: UsuarioAtualizar,
    db: Connection = Depends(get_db),
    usuario: dict = Depends(get_usuario_atual),
):
    # o id vem do token (usuario["id"]), nunca do corpo
    db.execute("UPDATE usuarios SET nome = ? WHERE id = ?", (dados.nome, usuario["id"]))
    db.commit()

    linha = db.execute(
        "SELECT id, nome, email, tipo FROM usuarios WHERE id = ?", (usuario["id"],)
    ).fetchone()
    return {"mensagem": "Dados atualizados com sucesso!", "usuario": dict(linha)}
