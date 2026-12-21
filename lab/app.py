"""App de LABORATÓRIO com falha proposital (SQL Injection no login).
Use apenas localmente, para estudo. Não use em produção."""
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (username TEXT, password TEXT)")
conn.execute("INSERT INTO users VALUES ('admin', 'senha-do-lab-123')")
conn.commit()


def login(username, password):
    # VULNERÁVEL: o SQL é montado juntando o que a pessoa digitou
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    return conn.execute(query).fetchone() is not None


if __name__ == "__main__":
    u = input("Usuário: ")
    p = input("Senha: ")
    print("Login OK" if login(u, p) else "Login negado")
