"""Versão corrigida do app de laboratório: consulta parametrizada
e senha armazenada como hash."""
import hashlib
import os
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (username TEXT, salt BLOB, pwd_hash BLOB)")


def _hash(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)


salt = os.urandom(16)
conn.execute("INSERT INTO users VALUES (?, ?, ?)", ("admin", salt, _hash("senha-do-lab-123", salt)))
conn.commit()


def login(username, password):
    # CORRIGIDO: parâmetros (?) separam o código SQL dos dados digitados
    row = conn.execute(
        "SELECT salt, pwd_hash FROM users WHERE username = ?", (username,)
    ).fetchone()
    if row is None:
        return False
    return _hash(password, row[0]) == row[1]


if __name__ == "__main__":
    u = input("Usuário: ")
    p = input("Senha: ")
    print("Login OK" if login(u, p) else "Login negado")
