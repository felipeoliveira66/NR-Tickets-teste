🎫 Sistema de Tickets
Sistema de gerenciamento de chamados (tickets) via terminal, com banco de dados SQLite e autenticação de usuário.

Funcionalidades
Login com senha hasheada (SHA-256)
CRUD completo de tickets (criar, listar, atualizar, excluir)
Busca de tickets por nome
Cadastro em massa de tickets
Estrutura 

├── __main__.py 
├── ticket.py      # CRUD + execução principal 
├── auth.py        # Funções de autenticação (login, cadastro) 
└── ticket.db      # Banco de dados SQLite (criado automaticamente)

Requisitos
Python 3.10
Bibliotecas padrão (sqlite3, hashlib, getpass) — sem dependências externas
Como executar
python __main__.py

Na primeira execução, o banco ticket.db é criado automaticamente.

Como cadastrar um usuário
Ainda não há tela de cadastro. Para criar um usuário manualmente, execute:

from auth import cadastrar_usuario
import sqlite3

db = sqlite3.connect("ticket.db")
cur = db.cursor()
cadastrar_usuario(cur, "admin", "sua_senha")
db.commit()
db.close()

Depois é só logar com o usuário e senha definidos.

Menu
Após o login, o menu apresenta:

Opção	Ação
1	Abrir novo ticket
2	Ver tickets abertos
3	Atualizar ticket
4	Excluir ticket
5	Buscar ticket por nome
0	Sair

Schema do banco
Tabela usuarios
Coluna	Tipo	Restrição
cod	INTEGER	PRIMARY KEY, AUTOINCREMENT
nome	TEXT	NOT NULL, UNIQUE
senha_hash	TEXT	NOT NULL

Tabela tickets
Coluna	Tipo	Restrição
cod	INTEGER	PRIMARY KEY, AUTOINCREMENT
nome	TEXT	NOT NULL
setor	TEXT	NOT NULL
description	TEXT	NOT NULL 

## EXECUÇÃO 

Linux/MacOS - 
# Clonar o repositório
git clone -b minha-feature https://github.com/felipeoliveira66/NR-Tickets-teste.git

# Entrar na pasta
cd NR-Tickets-teste

# Executar o sistema
python3 __main__.py 

Windowns - 
Abra o PowerShell e siga as instruções abaixo

git clone -b minha-feature https://github.com/felipeoliveira66/NR-Tickets-teste.git

cd NR-Tickets-teste

python __main__.py