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
            usuario["Nome"] = input("nome: ").strip().title()
            usuario["Idade"] = input("idade: ").strip()
            usuario["E-mail"] = input("e-mail ").strip()
            usuario["CPF"] = input("CPF").strip()
            usuario["Telefone"] = ("Telefone").strip()
            usuario.append(usuario)
