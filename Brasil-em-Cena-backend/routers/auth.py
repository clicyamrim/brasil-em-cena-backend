from sqlite3 import Connection

from fastapi import APIRouter, Depends, HTTPException

from database import get_db
from schemas import CadastroResposta, LoginDados, LoginResposta, UsuarioCreate
from seguranca import criar_token, gerar_hash, verificar_senha

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/cadastro", response_model=CadastroResposta, status_code=201)
def cadastrar_usuario(dados: UsuarioCreate, db: Connection = Depends(get_db)):
    # o e-mail é único
    existente = db.execute(
        "SELECT id FROM usuarios WHERE email = ?", (dados.email,)
    ).fetchone()
    if existente is not None:
        raise HTTPException(status_code=409, detail="Este email já está cadastrado.")

    # o banco guarda só o hash, nunca a senha; o tipo fica 'usuario' (padrão do banco)
    cursor = db.execute(
        "INSERT INTO usuarios (nome, email, senha_hash) VALUES (?, ?, ?)",
        (dados.nome, dados.email, gerar_hash(dados.senha)),
    )
    db.commit()

    linha = db.execute(
        "SELECT id, nome, email, tipo FROM usuarios WHERE id = ?", (cursor.lastrowid,)
    ).fetchone()
    return {"mensagem": "Conta criada com sucesso!", "usuario": dict(linha)}


@router.post("/login", response_model=LoginResposta)
def login(dados: LoginDados, db: Connection = Depends(get_db)):
    linha = db.execute("SELECT * FROM usuarios WHERE email = ?", (dados.email,)).fetchone()

    # a mesma mensagem para e-mail que não existe e para senha errada
    if linha is None or not verificar_senha(dados.senha, linha["senha_hash"]):
        raise HTTPException(status_code=401, detail="Email ou senha incorretos.")

    token = criar_token(linha["id"])
    return {
        "mensagem": "Login realizado com sucesso!",
        "access_token": token,
        "token_type": "bearer",
        "token": token,
        "usuario": {
            "id": linha["id"],
            "nome": linha["nome"],
            "email": linha["email"],
            "tipo": linha["tipo"],
        },
    }
