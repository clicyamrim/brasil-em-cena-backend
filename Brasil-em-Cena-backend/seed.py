import os

from dados_catalogo import popular_catalogo
from database import ARQUIVO_BANCO, conectar, criar_tabelas
from seguranca import gerar_hash

# Começa do zero: apaga o banco antigo e cria as tabelas de novo
if os.path.exists(ARQUIVO_BANCO):
    os.remove(ARQUIVO_BANCO)
criar_tabelas()

conexao = conectar()

# Eixos, filmes e a ligação entre eles (os dados ficam no dados_catalogo.py)
popular_catalogo(conexao)

# Usuários só para testar na sua máquina. A senha dos dois é "senha123".
# O administrador fica com o id 1 e a Maria com o id 2.
usuarios = [
    ("Administrador", "admin@exemplo.com", gerar_hash("senha123"), "admin"),
    ("Maria Exemplo", "maria@exemplo.com", gerar_hash("senha123"), "usuario"),
]
for usuario in usuarios:
    conexao.execute(
        "INSERT INTO usuarios (nome, email, senha_hash, tipo) VALUES (?, ?, ?, ?)",
        usuario,
    )

# Ordem das colunas: titulo_filme, eixo, justificativa, usuario_id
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
