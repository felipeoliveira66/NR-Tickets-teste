import sqlite3

NOME_TICKET = "ticket.db"

def criar_banco() -> bool:
    try:
        with sqlite3.connect(NOME_TICKET) as db:
            cur = db.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS tickets (cod INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, setor, description REAL NOT NULL);")
            return True
    except sqlite3.Error as erro:
        print(f"Falha na criação do ticket {erro}")
        return False


def abrir_ticket() -> bool:
    print(f"\n === NOVA SOLICITAÇÃO ===")
    print("\nRegistre o que você precisa. O time responsável acompanhará por aqui.")
    print("=" * 75)
    val_titulo = input("Título da solicitação: ").strip()
    if not val_titulo():
        print(f"[ERRO] É preciso informar um título para o chamado!")
        return False

    val_nome = input("Seu nome: ").strip()
    if not val_nome():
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
    if not val_setor():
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
    if not val_description():
        print(f"[ERRO] É necessário descrever o seu problema! ")
        return False

    try:
        with sqlite3.connect(NOME_TICKET) as db:
            cur = db.cursor()
            cur.execute("INSERT INTO tickets (nome, setor, description) VALUES (?, ?)",(val_nome, val_setor, val_description))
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
            if not primeiro():
                print(f"[AVISO] Nenhum ticket aberto!")
                return True

            print(f"\n" + "=" * 75)
            print(f"{'COD':<6} {'NOME':<28} {'SETOR':<28} {'DESCRIPTION':>8}")
            print(f"-" * 75)

            vcod, vnome, valtura = primeiro
            print(f"{vcod:<6} {vnome:<28} {vsetor:<28} {vdescription:>8}")

            for vcod, vnome, valtura in cur:
                print(f"{vcod:<6} {vnome:<28} {vsetor:<28} {vdescription:>8}")
 
            print(f"\n" + "=" * 75)
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao acessar os tickets {erro}")
        return False

def atualizar_ticket() -> bool:
    print(f"=== ATUALIZAR TICKET ===")

    tickets_abertos()

    entrada_cod = input("Informe o código do ticket:").strip()
