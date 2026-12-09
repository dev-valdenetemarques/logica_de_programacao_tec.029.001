# laço de repetição
while True:
    
    print('1 - Calcular média de aluno')
    print('2 - Sair do programa')
    opção = input('opção desejada: ').strip()

    match opção:
        case'1':
            aluno = input('Informe o nome do aluno:').strip().title()
            nota1 = int(input('Informe a primeira nota: '))
            nota2 = int(input('Informe a segunda nota:' ))


            média = int(nota1+nota2)/2
            print(f'Média de {aluno} é {média:.2f}')
            if média >=7:
                print(f'{aluno} etá aprovado.')
            else:
                print(f'{aluno} está reprovado ')
                continue
        case '2':
            
            print('Programa encerrado. ')
            break
        case _:
            print('Opção inválida. ')
            continue