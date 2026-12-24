from ticket import *
from auth import login

def exibir_menu():
    print("\n" + "=" * 60)
    print(f"|NR Tickets     |    CHAMADO TICKETS    |   User: {nome}  |")
    print("=" * 60)
    print("1 - Abrir ticket                                           |")
    print("2 - Tickets em aberto                                      |")
    print("3 - Atualizar ticket                                       |")
    print("4 - Excluir ticket                                         |")
    print("5 - Busca por nome                                         |")
    print("0 - Sair                                                   |")
    print("=" * 60)



def main():

    #cadastro_em_massa() #[IMPORTANTE] Executar apenas uma vez

    if not criar_banco():
        print("Algum problema aconteceu ao criar o banco! ")
        raise SystemExit

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()


        match opcao:
            case "1":  #Abrir Ticket
                if not abrir_ticket():
                    print("\n[ERRO] Não foi possível abrir o ticket. ")

            case "2":  #Tickets em aberto
                if not tickets_abertos():
                    print("\n[ERRO] Não foi possível mostrar os tickets abertos. ")

            case "3":  #Atualizar ticket
                if not atualizar_ticket():
                    print("\n[ERRO] Não foi possível atualizar o ticket. ")

            case "4":  #Excluir Ticket
                if not excluir_ticket():
                    print("\n[ERRO] Não foi possível excluir o ticket. ")

            case "5":  #Busca pelo nome
                if not buscar_ticket_por_nome():
                    print("\n[ERRO] Não foi possível buscar a pessoa pelo nome. ")

            case "0":  #Sair do sistema
                print("\nEncerrando sistema... ")
                break

            case _:
                print("\n[ERRO] Opção inválida! Escolha um valor entre 0 a 5!")

        input("Pressione ENTER para continuar... ")

if __name__ == "__main__":
    main()