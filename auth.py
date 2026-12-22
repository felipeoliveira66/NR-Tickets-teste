import sqlite3, hashlib, getpass

def cadastrar_usuario(cur, nome, senha):
    senha_hash = hashlib.sha256(senha.encode()).hexdigest()
    cur.execute("INSERT INTO usuarios (nome, senha_hash) VALUES (?, ?)", (nome, senha_hash))

def login(cur, nome, senha):
    senha_hash = hashlib.sha256(senha.encode()).hexdigest()
    cur.execute("SELECT nome FROM usuarios WHERE nome = ? AND senha_hash = ?", (nome, senha_hash))
    return cur.fetchone() is not None   