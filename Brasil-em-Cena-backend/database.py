import sqlite3

ARQUIVO_BANCO = "brasil_em_cena.db"


def conectar():
    conexao = sqlite3.connect(ARQUIVO_BANCO, check_same_thread=False)
    conexao.row_factory = sqlite3.Row 
    conexao.execute("PRAGMA foreign_keys = ON")  
    return conexao


def criar_tabelas():
    conexao = conectar()

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            senha_hash TEXT NOT NULL,
            tipo TEXT NOT NULL DEFAULT 'usuario'
                CHECK (tipo IN ('usuario', 'admin'))
        )
    """)

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS eixos_tematicos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            slug TEXT NOT NULL UNIQUE,
            nome TEXT NOT NULL,
            descricao TEXT NOT NULL
        )
    """)

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS filmes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            slug TEXT NOT NULL UNIQUE,
            tmdb_id INTEGER,
            titulo TEXT NOT NULL,
            sinopse TEXT NOT NULL DEFAULT '',
            ano INTEGER,
            duracao INTEGER,
            poster TEXT,
            direcao TEXT,
            contexto_geografico TEXT NOT NULL DEFAULT '',
            repertorio_enem TEXT NOT NULL DEFAULT ''
        )
    """)

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS filme_eixos (
            filme_id INTEGER NOT NULL,
            eixo_id INTEGER NOT NULL,
            PRIMARY KEY (filme_id, eixo_id),
            FOREIGN KEY (filme_id) REFERENCES filmes(id) ON DELETE CASCADE,
            FOREIGN KEY (eixo_id) REFERENCES eixos_tematicos(id) ON DELETE CASCADE
        )
    """)

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS sugestoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo_filme TEXT NOT NULL,
            ano INTEGER,
            justificativa TEXT NOT NULL DEFAULT '',
            eixo TEXT,
            status TEXT NOT NULL DEFAULT 'pendente'
                CHECK (status IN ('pendente', 'aprovada', 'recusada')),
            usuario_id INTEGER NOT NULL,
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
        )
    """)

    conexao.commit()
    conexao.close()


def get_db():
    conexao = conectar()
    try:
        yield conexao
    finally:
        conexao.close()
