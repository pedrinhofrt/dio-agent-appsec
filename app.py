"""Laboratório local e descartável. Não oferece serviço de rede."""
import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing


def derivar(senha, sal):
    return hashlib.scrypt(senha.encode(), salt=sal, n=2**14, r=8, p=1)


def laboratorio(nome, senha):
    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE usuarios (nome TEXT PRIMARY KEY, sal BLOB, resumo BLOB)")
    sal = secrets.token_bytes(16)
    banco.execute("INSERT INTO usuarios VALUES (?, ?, ?)", (nome, sal, derivar(senha, sal)))
    return banco


def buscar(banco, nome):
    return banco.execute(
        "SELECT sal, resumo FROM usuarios WHERE nome = ?", (nome,)
    ).fetchone()


def login(banco, nome, senha):
    registro = buscar(banco, nome)
    if registro is None:
        return False
    sal, resumo = registro
    return hmac.compare_digest(derivar(senha, sal), resumo)


if __name__ == "__main__":
    with closing(laboratorio("D'Ávila", "exemplo-local")) as db:
        print("Login com apóstrofo aceito?", login(db, "D'Ávila", "exemplo-local"))
