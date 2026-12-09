from sqlite3 import Connection

from fastapi import APIRouter, Depends, HTTPException

from database import get_db
from schemas import (
    SugestaoCreate,
    SugestaoEnviadaResposta,
    SugestaoListaRead,
    SugestaoRead,
    SugestaoStatus,
)
from seguranca import get_admin_atual, get_usuario_atual

router = APIRouter(prefix="/api/sugestoes", tags=["sugestoes"])

COLUNAS = "id, titulo_filme, eixo, justificativa, status, usuario_id"


def buscar_sugestao(id: int, db: Connection) -> dict:
    linha = db.execute(f"SELECT {COLUNAS} FROM sugestoes WHERE id = ?", (id,)).fetchone()
    if linha is None:
        raise HTTPException(status_code=404, detail="Sugestão não encontrada.")
    return dict(linha)


def conferir_dono(sugestao: dict, usuario: dict):
    # só quem enviou a sugestão mexe nela
    if sugestao["usuario_id"] != usuario["id"]:
        raise HTTPException(status_code=403, detail="Você não é o autor desta sugestão.")


def conferir_eixo(eixo: str | None, db: Connection):
    # se veio um eixo, ele precisa existir
    if eixo is None:
        return
    linha = db.execute("SELECT id FROM eixos_tematicos WHERE slug = ?", (eixo,)).fetchone()
    if linha is None:
        raise HTTPException(status_code=400, detail="Eixo inválido.")


@router.post("", response_model=SugestaoEnviadaResposta, status_code=201)
def enviar_sugestao(
    dados: SugestaoCreate,
    db: Connection = Depends(get_db),
    usuario: dict = Depends(get_usuario_atual),
):
    conferir_eixo(dados.eixo, db)

    # o autor vem do token (usuario["id"]), nunca do corpo
    cursor = db.execute(
        "INSERT INTO sugestoes (titulo_filme, eixo, justificativa, usuario_id) VALUES (?, ?, ?, ?)",
        (dados.titulo_filme, dados.eixo, dados.justificativa, usuario["id"]),
    )
    db.commit()
    return {
        "mensagem": "Sugestão enviada com sucesso!",
        "sugestao": buscar_sugestao(cursor.lastrowid, db),
    }


@router.get("", response_model=list[SugestaoListaRead])
def listar_sugestoes(
    db: Connection = Depends(get_db),
    usuario: dict = Depends(get_usuario_atual),
):
    # O admin vê todas as sugestões; o usuário comum vê só as próprias.
    if usuario["tipo"] == "admin":
        linhas = db.execute(
            """SELECT s.id, s.titulo_filme, s.eixo, s.justificativa, s.status,
                      s.usuario_id, u.nome AS usuario_nome
               FROM sugestoes s
               JOIN usuarios u ON u.id = s.usuario_id
               ORDER BY s.id DESC"""
        ).fetchall()
    else:
        linhas = db.execute(
            """SELECT s.id, s.titulo_filme, s.eixo, s.justificativa, s.status,
                      s.usuario_id, u.nome AS usuario_nome
               FROM sugestoes s
               JOIN usuarios u ON u.id = s.usuario_id
               WHERE s.usuario_id = ?
               ORDER BY s.id DESC""",
            (usuario["id"],),
        ).fetchall()
    return [dict(linha) for linha in linhas]


@router.get("/{id}", response_model=SugestaoRead)
def detalhar_sugestao(
    id: int,
    db: Connection = Depends(get_db),
    usuario: dict = Depends(get_usuario_atual),
):
    sugestao = buscar_sugestao(id, db)  # 404 se não existe
    if usuario["tipo"] != "admin":
        conferir_dono(sugestao, usuario)  # 403 se não é o autor
    return sugestao


@router.put("/{id}", response_model=SugestaoEnviadaResposta)
def editar_sugestao(
    id: int,
    dados: SugestaoCreate,
    db: Connection = Depends(get_db),
    usuario: dict = Depends(get_usuario_atual),
):
    existente = buscar_sugestao(id, db)  # 404 se não existe
    conferir_dono(existente, usuario)  # 403 se não é o autor (nem o admin edita o texto)
    conferir_eixo(dados.eixo, db)

    db.execute(
        "UPDATE sugestoes SET titulo_filme = ?, eixo = ?, justificativa = ? WHERE id = ?",
        (dados.titulo_filme, dados.eixo, dados.justificativa, id),
    )
    db.commit()
    return {"mensagem": "Sugestão atualizada com sucesso!", "sugestao": buscar_sugestao(id, db)}


@router.patch("/{id}/status", response_model=SugestaoEnviadaResposta)
def mudar_status_da_sugestao(
    id: int,
    dados: SugestaoStatus,
    db: Connection = Depends(get_db),
    admin: dict = Depends(get_admin_atual),  # 401 sem token, 403 se não é admin
):
    buscar_sugestao(id, db)  # 404 se não existe
    db.execute("UPDATE sugestoes SET status = ? WHERE id = ?", (dados.status, id))
    db.commit()
    return {"mensagem": "Status atualizado com sucesso!", "sugestao": buscar_sugestao(id, db)}


@router.delete("/{id}", status_code=204)
def excluir_sugestao(
    id: int,
    db: Connection = Depends(get_db),
    usuario: dict = Depends(get_usuario_atual),
):
    existente = buscar_sugestao(id, db)  # 404 se não existe
    if usuario["tipo"] != "admin":
        conferir_dono(existente, usuario)  # o autor apaga a própria; o admin apaga qualquer uma
    db.execute("DELETE FROM sugestoes WHERE id = ?", (id,))
    db.commit()
