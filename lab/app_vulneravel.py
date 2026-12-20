"""
EXEMPLO EDUCACIONAL INTENCIONALMENTE VULNERÁVEL (APENAS LABORATÓRIO LOCAL).

Objetivo: servir como entrada para revisão de código AppSec com o DIO Agent,
demonstrando dois problemas clássicos em um login simples:
1. Consulta SQL montada por concatenação de string (risco de SQL Injection).
2. Armazenamento e comparação de senha em texto puro.

Nunca utilize este padrão em aplicações reais. Veja a versão corrigida em
`lab/app_corrigido.py`.
"""

import sqlite3


def criar_banco_em_memoria() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, senha TEXT)"
    )
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES ('estudante', 'senha_demo_123')"
    )
    conn.commit()
    return conn


def autenticar_inseguro(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    """NÃO USAR EM PRODUÇÃO: concatena entrada do usuário diretamente no SQL."""
    cursor = conn.cursor()
    query = (
        "SELECT id FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    cursor.execute(query)
    return cursor.fetchone() is not None


if __name__ == "__main__":
    conexao = criar_banco_em_memoria()
    print("Login válido (demo):", autenticar_inseguro(conexao, "estudante", "senha_demo_123"))
    print("Login inválido (demo):", autenticar_inseguro(conexao, "estudante", "errada"))
    conexao.close()
