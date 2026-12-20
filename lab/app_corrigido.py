"""
VERSÃO CORRIGIDA DO EXEMPLO EDUCACIONAL DE LOGIN (APENAS LABORATÓRIO LOCAL).

Mitigações aplicadas em relação a `lab/app_vulneravel.py`:
1. Consulta parametrizada (Prepared Statement com `?`), separando comando SQL
   dos dados digitados pelo usuário — mitiga SQL Injection na raiz.
2. Hash de senha com `hashlib.scrypt` e salt aleatório por usuário (nunca salva
   senha em texto puro).
3. Comparação em tempo constante com `hmac.compare_digest`.
"""

import hashlib
import hmac
import os
import sqlite3


def gerar_hash_senha(senha: str) -> tuple[bytes, bytes]:
    salt = os.urandom(16)
    senha_hash = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return salt, senha_hash


def verificar_senha(senha: str, salt: bytes, hash_esperado: bytes) -> bool:
    hash_calculado = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)


def criar_banco_em_memoria() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            usuario TEXT UNIQUE NOT NULL,
            salt BLOB NOT NULL,
            senha_hash BLOB NOT NULL
        )
        """
    )
    salt, senha_hash = gerar_hash_senha("senha_demo_123")
    cursor.execute(
        "INSERT INTO usuarios (usuario, salt, senha_hash) VALUES (?, ?, ?)",
        ("estudante", salt, senha_hash),
    )
    conn.commit()
    return conn


def autenticar_seguro(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    """Consulta parametrizada + verificação segura de hash."""
    if not usuario or not senha:
        return False

    cursor = conn.cursor()
    cursor.execute(
        "SELECT salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    )
    registro = cursor.fetchone()
    if registro is None:
        return False

    salt, senha_hash = registro
    return verificar_senha(senha, salt, senha_hash)


if __name__ == "__main__":
    conexao = criar_banco_em_memoria()
    print("Login válido (demo):", autenticar_seguro(conexao, "estudante", "senha_demo_123"))
    print("Login inválido (demo):", autenticar_seguro(conexao, "estudante", "errada"))
    conexao.close()
