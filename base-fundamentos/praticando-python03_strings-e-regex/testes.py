import re
import os

def titulo(texto):
    os.system('cls')
    print(texto.upper())
    print('-' * (len(texto) + 1), '\n')

def teste():
    selec = -1
    exemplos = {1:'search', 2:'match', 3:'findall', 4:'sub'}

    while True:
        titulo('Testes de Strings e Regex')

        try:
            for i in exemplos.keys():
                print(f'{i} - {exemplos[i]}', end=' | ')
            print('\n')
            selec = int(input('Digite 0 para sair ou selecione um exemplo: '))
        except: input('Erro: Digite um número válido!'); teste()

        if selec == 0 : break
        elif selec == 1: print(re.search(r'\d+', 'Há 1234 alunos'))
        elif selec == 2: print(re.match(r'abc', 'abcdef')) 
        elif selec == 3: print(re.findall(r'\d+', 'Eu tenho 3 gatos e 2 cachorros')) 
        elif selec == 4: print(re.sub(r'\d', '*', 'Pin: 31415')) 
        
        print()
        if input('Para parar digite 0: ') == '0': break

teste()