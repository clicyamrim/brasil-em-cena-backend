from sqlite3 import Connection

from fastapi import APIRouter, Depends, HTTPException

from database import get_db
from schemas import EixoCreate, EixoRead
from seguranca import get_admin_atual

router = APIRouter(prefix="/api/eixos", tags=["eixos"])


def buscar_eixo(slug: str, db: Connection) -> dict:
    linha = db.execute(
        "SELECT id, slug, nome, descricao FROM eixos_tematicos WHERE slug = ?", (slug,)
    ).fetchone()
    if linha is None:
        raise HTTPException(status_code=404, detail="Eixo não encontrado.")
    return dict(linha)


def conferir_slug_livre(slug: str, db: Connection, ignorar_id: int | None = None):
    linha = db.execute("SELECT id FROM eixos_tematicos WHERE slug = ?", (slug,)).fetchone()
    if linha is not None and linha["id"] != ignorar_id:
        raise HTTPException(status_code=409, detail="Já existe um eixo com este slug.")


@router.get("", response_model=list[EixoRead])
def listar_eixos(db: Connection = Depends(get_db)):
    linhas = db.execute(
        "SELECT id, slug, nome, descricao FROM eixos_tematicos ORDER BY id"
    ).fetchall()
    return [dict(linha) for linha in linhas]


@router.get("/{slug}", response_model=EixoRead)
def detalhar_eixo(slug: str, db: Connection = Depends(get_db)):
    return buscar_eixo(slug, db)


@router.post("", response_model=EixoRead, status_code=201)
def cadastrar_eixo(
    eixo: EixoCreate,
    db: Connection = Depends(get_db),
    admin: dict = Depends(get_admin_atual),  # 401 sem token, 403 se não é admin
):
    conferir_slug_livre(eixo.slug, db)  # 409 se já existe
    db.execute(
        "INSERT INTO eixos_tematicos (slug, nome, descricao) VALUES (?, ?, ?)",
        (eixo.slug, eixo.nome, eixo.descricao),
    )
    db.commit()
    return buscar_eixo(eixo.slug, db)


@router.put("/{slug}", response_model=EixoRead)
def editar_eixo(
    slug: str,
    eixo: EixoCreate,
    db: Connection = Depends(get_db),
    admin: dict = Depends(get_admin_atual),
):
    existente = buscar_eixo(slug, db)  # 404 se não existe
    conferir_slug_livre(eixo.slug, db, ignorar_id=existente["id"])  # 409 se o novo slug é de outro eixo

    db.execute(
        "UPDATE eixos_tematicos SET slug = ?, nome = ?, descricao = ? WHERE id = ?",
        (eixo.slug, eixo.nome, eixo.descricao, existente["id"]),
    )
    # as sugestões guardam o slug do eixo como texto, então acompanham a troca
    db.execute("UPDATE sugestoes SET eixo = ? WHERE eixo = ?", (eixo.slug, slug))
    db.commit()
    return buscar_eixo(eixo.slug, db)


@router.delete("/{slug}", status_code=204)
def excluir_eixo(
    slug: str,
    db: Connection = Depends(get_db),
    admin: dict = Depends(get_admin_atual),
):
    existente = buscar_eixo(slug, db)  # 404 se não existe
    # as sugestões ficam sem eixo; o filme_eixos é apagado junto (ON DELETE CASCADE)
    db.execute("UPDATE sugestoes SET eixo = NULL WHERE eixo = ?", (slug,))
    db.execute("DELETE FROM eixos_tematicos WHERE id = ?", (existente["id"],))
    db.commit()
