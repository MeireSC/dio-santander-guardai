#!/usr/bin/env python3
"""
Login CORRIGIDO — consulta parametrizada.

Os valores do usuario viajam separados do comando SQL (placeholders ?),
entao a entrada nunca vira comando: a injecao deixa de funcionar e o
login legitimo continua funcionando. Banco em memoria, dados ficticios.
"""

import sqlite3


def criar_banco() -> sqlite3.Connection:
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
    conexao.execute("INSERT INTO usuarios VALUES ('admin', 'senha-forte-de-teste')")
    conexao.execute("INSERT INTO usuarios VALUES ('maria', 'outra-senha-de-teste')")
    return conexao


def login(conexao: sqlite3.Connection, nome: str, senha: str) -> bool:
    # CORRECAO: consulta parametrizada (dado separado de comando).
    consulta = "SELECT * FROM usuarios WHERE nome = ? AND senha = ?"
    return conexao.execute(consulta, (nome, senha)).fetchone() is not None


if __name__ == "__main__":
    banco = criar_banco()
    print("Login legitimo (admin/senha correta):", login(banco, "admin", "senha-forte-de-teste"))
    print("Login com senha errada:", login(banco, "admin", "errada"))
    print("Tentativa de injecao no campo nome:", login(banco, "admin' --", "qualquer"))
