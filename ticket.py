import sqlite3, textwrap
from auth import *

NOME_TICKET = "ticket.db"

def criar_banco() -> bool:
    try:
        with sqlite3.connect(NOME_TICKET) as db:
            cur = db.cursor()
            cur.execute("""CREATE TABLE IF NOT EXISTS usuarios (cod INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL UNIQUE, senha_hash TEXT NOT NULL)""")
            
            cur.execute("""CREATE TABLE IF NOT EXISTS tickets (cod INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, setor TEXT NOT NULL, description TEXT NOT NULL);""")
            return True
    except sqlite3.Error as erro:
        print(f"Falha na criação do ticket {erro}")
        return False


def cadastro_em_massa():
    cad_tickets = [
        ("1", "Gustavo", "TI", "?"),
        ("2", "Gabriela", "Adm", "?"),
        ("3", "Felipe", "Engenharia", "?"),
        ("4", "Pedro", "Recep", "?"),
    ]


    try: 
        with sqlite3.connect(NOME_TICKET) as db:
            cur = db.cursor()
            cur.executemany("INSERT INTO tickets (cod, nome, setor, description) VALUES (?, ?, ?, ?)", cad_tickets)
    except sqlite3.Error as erro:
        print("[ERRO] Falha ao fazer cadastro em massa. ")  


def abrir_ticket() -> bool:
    print(f"\n === NOVA SOLICITAÇÃO ===")
    print("\nRegistre o que você precisa. O time responsável acompanhará por aqui.")
    print("=" * 75)
    val_titulo = input("Título da solicitação: ").strip()
    if not val_titulo:
        print(f"[ERRO] É preciso informar um título para o chamado!")
        return False

    val_nome = input("Seu nome: ").strip()
    if not val_nome:
        print(f"[ERRO] Informe o seu nome! ")
        return False

    try:
        nome = str(val_nome)
        float(nome)
        print("[ERRO] Corrija o seu nome. ")
        return False

    except ValueError:
        pass

    val_setor = input("Informe o seu setor: ").strip()
    if not val_setor:
        print(f"[ERRO] Informe o seu setor! ")
        return False

    try:
        setor = str(val_setor)
        float(setor)
        print(f"[ERRO] Informe o seu setor corretamente...")
        return False

    except ValueError:
        pass

    val_description = input("Descrição: ").strip()
    if not val_description:
        print(f"[ERRO] É necessário descrever o seu problema! ")
        return False

    try:
        with sqlite3.connect(NOME_TICKET) as db:
            cur = db.cursor()
            cur.execute("INSERT INTO tickets (nome, setor, description) VALUES (?, ?, ?)",(val_nome, val_setor, val_description))
            print(f"[Sucesso] {val_nome}, seu ticket foi enviado com sucesso!")
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Fala ao cadastrar ticket {erro}")
        return False


def tickets_abertos() -> bool:
    try:
        with sqlite3.connect(NOME_TICKET) as db:
            cur = db.cursor()
            cur.execute("SELECT cod, nome, setor, description FROM tickets ORDER BY nome;")
            primeiro = cur.fetchone()
            if not primeiro:
                print(f"[AVISO] Nenhum ticket aberto!")
                return True

            print(f"\n" + "=" * 90)
            print(f"{'COD':<6} {'NOME':<15} {'SETOR':<28} {'DESCRIPTION':>2}")
            print(f"-" * 90)

            vcod, vnome, vsetor, vdescription = primeiro
            print(f"{vcod:<6} {vnome:<15} {vsetor:<28} {vdescription:>2}")

            for vcod, vnome, vsetor, vdescription in cur:
                print(f"{vcod:<6} {vnome:<15} {vsetor:<28} {vdescription:>2}")
 
            print(f"\n" + "=" * 90)
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao acessar os tickets {erro}")
        return False

def atualizar_ticket() -> bool:
    print(f"=== ATUALIZAR TICKET ===")

    tickets_abertos()

    entrada_cod = input("Informe o código do ticket:").strip()
    if not entrada_cod:
        print(f"[ERRO] Código inválido!")
        return False

    vcod = int(entrada_cod)

    try:
        with sqlite3.connect(NOME_TICKET) as db:
            cur = db.cursor()
            cur.execute("SELECT nome, setor, description FROM tickets WHERE cod =?;", (vcod,))
            tickets = cur.fetchone()

            if not tickets:
                print(f"[ERRO] Ticket com o código {vcod} não foi encontrado!")
                return False

            vnome, vsetor, vdescription = tickets

            print(f"[ALERTA] Pressione ENTER sem digitar nada para manter as informações atuais.")


            nnome = input(f"Novo nome [{vnome}]:").strip()

            if not nnome:
                nnome = vnome

            nsetor = input(f"Novo setor [{vsetor}]:").strip()

            if not nsetor:
                nsetor = vsetor

            ndescription = input(f"Descrição do problema [{vdescription}]:").strip()

            if not ndescription:
                ndescription = vdescription

            cur.execute("UPDATE tickets SET nome = ?, setor = ?, description = ? WHERE cod=?;",(nnome, nsetor, ndescription, vcod))
            print(f"O {tickets}: {vcod} foi alterado com sucesso!")

    except sqlite3.Error as erro:
        print(f"[ERRO] Falha no banco: {erro}")

def excluir_ticket() -> bool:
    print(f"=== EXCLUIR TICKET ===")

    tickets_abertos()
    entrada_cod = input("Digite o código do ticket:").strip()
    if not entrada_cod.isdigit():
        print(f"[ERRO] Não foi possível exluir o ticket.")
        return False

    vcod = int(entrada_cod)

    try:
        with sqlite3.connect(NOME_TICKET) as db:
            cur = db.cursor()
            cur.execute("SELECT nome, setor, description FROM tickets WHERE cod = ?;", (vcod,))
            ticket = cur.fetchone()

            if not ticket:
                print(f"[ERRO] Ticket com o código {vcod} não encontrado!")
                return False

            vnome, vsetor, vdescription = ticket
            print(f"\nTicket {vcod} encontrado.")

            conf = input("Deseja excluir o ticket? s/N: ")

            if conf not in ("s", "S"):
                print(f"[AVISO] Processo de exclusão cancelado!")
                return True

            cur.execute("DELETE FROM tickets WHERE cod = ?;", (vcod,))
            print(f"[AVISO] Ticket {vcod} foi excluido com sucesso!")
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao excluir ticket: {erro}")

def buscar_ticket_por_nome() -> bool:
    print(f"=== BUSCAR TICKET ===")

    termo = input("\nDigite o nome para buscar o ticket: ")

    if not termo:
        print("[AVISO] Você precisa adicionar um nome!")
        return False

    try:
        with sqlite3.connect(NOME_TICKET) as db:
            cur = db.cursor()
            cur.execute("SELECT cod, nome, setor, description FROM tickets WHERE nome LIKE ? ORDER BY nome;", (f"%{termo}%",))

            primeiro = cur.fetchone()
            if not primeiro:
                print(f"[WARNING] Nenhum ticket foi encontrado com '{termo}'.")
                return True

           
            print(f"\n" + "=" * 75)
            print(f"{'CÓD':<6} {'NOME':<28} {'SETOR':<28} {'DESCRIPTION':>8}")
            print(f"-" * 75)

            vcod, vnome, vsetor, vdescription = primeiro
            print(f"{vcod:<6} {vnome:<28} {vsetor:<28} {vdescription:>8}") # type: ignore

            for vcod, vnome, vsetor, vdescription in cur:
                print(f"{vcod:<6} {vnome:<28} {vsetor:<28} {vdescription:>8}")
 
            print(f"\n" + "=" * 75)
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao buscar no banco! {erro}")
        return False


# ===== EXECUÇÃO =====
criar_banco()

db = sqlite3.connect(NOME_TICKET)
cur = db.cursor()

print("==== LOGIN ====")
nome = input("Usuário: ")
senha = getpass.getpass("Senha: ")
if not login(cur, nome, senha):
    print("[ERRO] Credenciais inválidas!")
else:
    print(f"[OK] Bem-vindo, {nome}!")
    while True:
        print("\n1. Abrir ticket\n2. Ver tickets\n3. Atualizar\n4. Excluir\n5. Buscar\n0. Sair")
        op = input("Opção: ")
        if op == "1": abrir_ticket()
        elif op == "2": tickets_abertos()
        elif op == "3": atualizar_ticket()
        elif op == "4": excluir_ticket()
        elif op == "5": buscar_ticket_por_nome()
        elif op == "0": break

db.close()

    

