#!/usr/bin/env python3
"""
Login VULNERAVEL a SQL Injection — exemplo de laboratorio do GuardAI.

A consulta e montada concatenando a entrada do usuario, entao uma entrada
maliciosa vira parte do comando SQL. NUNCA use este padrao em producao.
Banco SQLite em memoria, dados ficticios, apenas para estudo.
"""

import sqlite3


def criar_banco() -> sqlite3.Connection:
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
    conexao.execute("INSERT INTO usuarios VALUES ('admin', 'senha-forte-de-teste')")
    conexao.execute("INSERT INTO usuarios VALUES ('maria', 'outra-senha-de-teste')")
    return conexao


def login(conexao: sqlite3.Connection, nome: str, senha: str) -> bool:
    # FALHA: concatenacao direta da entrada na consulta (SQL Injection).
    consulta = f"SELECT * FROM usuarios WHERE nome = '{nome}' AND senha = '{senha}'"
    return conexao.execute(consulta).fetchone() is not None


if __name__ == "__main__":
    banco = criar_banco()
    print("Login legitimo (admin/senha correta):", login(banco, "admin", "senha-forte-de-teste"))
    print("Login com senha errada:", login(banco, "admin", "errada"))
    print("Tentativa de injecao no campo nome:", login(banco, "admin' --", "qualquer"))
