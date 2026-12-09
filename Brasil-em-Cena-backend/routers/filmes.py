from sqlite3 import Connection

from fastapi import APIRouter, Depends, HTTPException

from database import get_db
from schemas import FilmeCreate, FilmeRead
from seguranca import get_admin_atual

router = APIRouter(prefix="/api/filmes", tags=["filmes"])


def slugs_dos_eixos(filme_id: int, db: Connection) -> list[str]:
    # na ordem em que foram cadastrados
    ligacoes = db.execute(
        """SELECT e.slug
           FROM filme_eixos fe
           JOIN eixos_tematicos e ON e.id = fe.eixo_id
           WHERE fe.filme_id = ?
           ORDER BY fe.rowid""",
        (filme_id,),
    ).fetchall()
    return [ligacao["slug"] for ligacao in ligacoes]


def buscar_filme(slug: str, db: Connection) -> dict:
    linha = db.execute("SELECT * FROM filmes WHERE slug = ?", (slug,)).fetchone()
    if linha is None:
        raise HTTPException(status_code=404, detail="Filme não encontrado.")
    filme = dict(linha)
    filme["eixos"] = slugs_dos_eixos(filme["id"], db)
    return filme


def ids_dos_eixos(slugs: list[str], db: Connection) -> list[int]:
    # todo eixo informado precisa existir (dict.fromkeys tira os repetidos)
    ids = []
    for slug in dict.fromkeys(slugs):
        linha = db.execute("SELECT id FROM eixos_tematicos WHERE slug = ?", (slug,)).fetchone()
        if linha is None:
            raise HTTPException(status_code=400, detail=f"Eixo inválido: {slug}.")
        ids.append(linha["id"])
    return ids


def conferir_slug_livre(slug: str, db: Connection, ignorar_id: int | None = None):
    linha = db.execute("SELECT id FROM filmes WHERE slug = ?", (slug,)).fetchone()
    if linha is not None and linha["id"] != ignorar_id:
        raise HTTPException(status_code=409, detail="Já existe um filme com este slug.")


@router.get("", response_model=list[FilmeRead])
def listar_filmes(
    q: str | None = None,
    eixo: str | None = None,
    db: Connection = Depends(get_db),
):
    linhas = db.execute("SELECT * FROM filmes ORDER BY id").fetchall()

    # slugs dos eixos de cada filme (na ordem em que foram cadastrados)
    ligacoes = db.execute(
        """SELECT fe.filme_id, e.slug
           FROM filme_eixos fe
           JOIN eixos_tematicos e ON e.id = fe.eixo_id
           ORDER BY fe.rowid"""
    ).fetchall()
    eixos_por_filme = {}
    for ligacao in ligacoes:
        eixos_por_filme.setdefault(ligacao["filme_id"], []).append(ligacao["slug"])

    filmes = []
    for linha in linhas:
        filme = dict(linha)
        filme["eixos"] = eixos_por_filme.get(filme["id"], [])
        filmes.append(filme)

    # Cada filtro só é aplicado se veio na URL
    if eixo:
        filmes = [f for f in filmes if eixo in f["eixos"]]
    if q:
        termo = q.lower()
        filmes = [f for f in filmes if termo in f["titulo"].lower()]

    return filmes


@router.get("/{slug}", response_model=FilmeRead)
def detalhar_filme(slug: str, db: Connection = Depends(get_db)):
    return buscar_filme(slug, db)


@router.post("", response_model=FilmeRead, status_code=201)
def cadastrar_filme(
    filme: FilmeCreate,
    db: Connection = Depends(get_db),
    admin: dict = Depends(get_admin_atual),  # 401 sem token, 403 se não é admin
):
    conferir_slug_livre(filme.slug, db)  # 409 se já existe
    ids = ids_dos_eixos(filme.eixos, db)  # 400 se algum eixo não existe

    cursor = db.execute(
        """INSERT INTO filmes (slug, titulo, ano, direcao, poster, sinopse,
               contexto_geografico, repertorio_enem)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (
            filme.slug,
            filme.titulo,
            filme.ano,
            filme.direcao,
            filme.poster,
            filme.sinopse,
            filme.contexto_geografico,
            filme.repertorio_enem,
        ),
    )
    for eixo_id in ids:
        db.execute(
            "INSERT INTO filme_eixos (filme_id, eixo_id) VALUES (?, ?)",
            (cursor.lastrowid, eixo_id),
        )
    db.commit()
    return buscar_filme(filme.slug, db)


@router.put("/{slug}", response_model=FilmeRead)
def editar_filme(
    slug: str,
    filme: FilmeCreate,
    db: Connection = Depends(get_db),
    admin: dict = Depends(get_admin_atual),
):
    existente = buscar_filme(slug, db)  # 404 se não existe
    conferir_slug_livre(filme.slug, db, ignorar_id=existente["id"])  # 409 se o novo slug é de outro filme
    ids = ids_dos_eixos(filme.eixos, db)

    db.execute(
        """UPDATE filmes SET slug = ?, titulo = ?, ano = ?, direcao = ?, poster = ?,
               sinopse = ?, contexto_geografico = ?, repertorio_enem = ?
           WHERE id = ?""",
        (
            filme.slug,
            filme.titulo,
            filme.ano,
            filme.direcao,
            filme.poster,
            filme.sinopse,
            filme.contexto_geografico,
            filme.repertorio_enem,
            existente["id"],
        ),
    )
    # troca a lista de eixos inteira pela que veio no corpo
    db.execute("DELETE FROM filme_eixos WHERE filme_id = ?", (existente["id"],))
    for eixo_id in ids:
        db.execute(
            "INSERT INTO filme_eixos (filme_id, eixo_id) VALUES (?, ?)",
            (existente["id"], eixo_id),
        )
    db.commit()
    return buscar_filme(filme.slug, db)


@router.delete("/{slug}", status_code=204)
def excluir_filme(
    slug: str,
    db: Connection = Depends(get_db),
    admin: dict = Depends(get_admin_atual),
):
    existente = buscar_filme(slug, db)  # 404 se não existe
    # o filme_eixos é apagado junto (ON DELETE CASCADE)
    db.execute("DELETE FROM filmes WHERE id = ?", (existente["id"],))
    db.commit()
