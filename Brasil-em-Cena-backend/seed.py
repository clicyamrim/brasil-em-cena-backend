import os

from dados_catalogo import popular_catalogo
from database import ARQUIVO_BANCO, conectar, criar_tabelas
from seguranca import gerar_hash

if os.path.exists(ARQUIVO_BANCO):
    os.remove(ARQUIVO_BANCO)
criar_tabelas()

conexao = conectar()

popular_catalogo(conexao)


usuarios = [
    ("Administrador", "admin@exemplo.com", gerar_hash("senha123"), "admin"),
    ("Maria Exemplo", "maria@exemplo.com", gerar_hash("senha123"), "usuario"),
]
for usuario in usuarios:
    conexao.execute(
        "INSERT INTO usuarios (nome, email, senha_hash, tipo) VALUES (?, ?, ?, ?)",
        usuario,
    )

sugestoes = [
    (
        "Cinema, Aspirinas e Urubus",
        "regional",
        "Mostra a migração de um alemão pelo sertão nordestino.",
        2,
    ),
    ("Terra em Transe", None, "", 1),
]
for sugestao in sugestoes:
    conexao.execute(
        "INSERT INTO sugestoes (titulo_filme, eixo, justificativa, usuario_id) VALUES (?, ?, ?, ?)",
        sugestao,
    )

conexao.commit()
conexao.close()

print(
    f"Banco {ARQUIVO_BANCO} criado com o catálogo, {len(usuarios)} usuários "
    f"e {len(sugestoes)} sugestões."
)
