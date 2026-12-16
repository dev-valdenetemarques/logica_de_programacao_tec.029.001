# TODO: exe_04.py
# Crie um programa em que o usuário monta uma lista de nomes de
# pessoas, e o programa exibe a lista em ordem alfabética.

import os


nomes = []

while True:
    nome = input("digite um nome:(ou fim para encerrar:)")
    if nome.lower() == "fim":
       break
    nomes.append(nome)
                                                           
nomes.sort()
print("lista em ordem alfabética:")
for nome in nomes:
    print(nome)


    
    






