from agenda import Agenda

def menu():
    controleAgenda = Agenda()
    while True:
        print("1 - Inserir contato")
        print("2 - Listar contatos")
        print("3 - Atualizar contato")
        print("4 - Deletar contato")
        print("0 - Sair")
        
        opc = input("Digite sua opção: ")

        if(opc == "1"):
            controleAgenda.inserir_contato()
        elif(opc == "2"):
            controleAgenda.listar_contato()
        elif(opc == "3"):
            controleAgenda.atualizar_contato()
        elif(opc == "4"):
            controleAgenda.excluir_contato()
        elif(opc == "0"):
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()