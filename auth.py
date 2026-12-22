import sqlite3, hashlib, getpass

NOME_TICKET = "ticket.db"

def cadastrar_usuario(cur, name, senha):
    senha_hash = hashlib.sha256(senha.encode()).hexdigest()
    cur = db.cursor()
    cur.execute("INSERT INTO usuarios (name, senha_hash) VALUES (?, ?)", (name, senha_hash))

def login(cur, name, senha):
    senha_hash = hashlib.sha256(senha.encode()).hexdigest()
    cur = db.cursor()
    cur.execute("SELECT name FROM usuarios WHERE name = ? AND senha_hash = ?", (name, senha_hash))
    return cur.fetchone() is not None  # True = logado


with sqlite3.connect(NOME_TICKET) as db:
    cur = db.cursor()

# No menu principal:
usuario_logado = None

if not usuario_logado:
    print(f"==== LOGIN ====")
    name = input("Usuário: ")
    senha = getpass.getpass("Senha: ")
    if not login(cur, name, senha):
        print("[ERRO] Credenciais inválidas!")
    else:
        usuario_logado = name
        print(f"[OK] Bem-vindo, {usuario_logado}!")

# Somente aqui o CRUD fica acessível:
if usuario_logado:
    # ... abrir_ticket(), tickets_abertos(), atualizar_ticket(), excluir_ticket()
    pass   