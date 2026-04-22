import os

repeticao = 0
num = [0]
os.system('cls')
while repeticao < 10: 
    repeticao += 1
    if not repeticao == 3: num.append(repeticao)
    else: continue
    if repeticao == 5 and input('\nDigite 1 para parar na metade: ') == '1': break
print('\nLista de números:', num, '\n')