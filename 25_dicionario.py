# TODO: exe_05.py
# Crie um programa em que o usuário possa cadastrar quantos
# usuários quiser, com os seguintes daddos:
# - Nome
# - Idade
# - E-mail
# - CPF
# - Telefone
# Ao final, o programa exibe a lista com os dados dos usuários
# cadastrados.
# NOTE: BOM PROGRAMA!!!


usuarios = []


while True:
    print("1 - cadastrar usuário")
    print("2 - sair e exibir lista")

    opcao = int(input("Escolha uma opção:"))
    match opcao:
        case 1:
            usuario = {}
            usuario["Nome"] = input("Nome: ").strip().title()
            usuario["Idade"] = input("Idade: ").strip()
            usuario["E-mail"] = input("E-mail: ").strip()
            usuario["CPF"] = input("CPF: ").strip()
            usuario["Telefone"] = input("Telefone: ").strip()
            usuarios.append(usuario)
            print("Usuário cadastrado")
        case 2:
            print("Lista de usuários cadastrados")
            for usuario in usuarios:
             print(usuario)
            print("Saindo...")
            break
        case _:
            print("Opção inválida!Tente novamente.")

