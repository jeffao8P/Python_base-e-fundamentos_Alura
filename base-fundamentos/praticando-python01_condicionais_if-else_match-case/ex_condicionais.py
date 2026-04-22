import os

def titulo(texto):
    os.system('cls')
    print(texto.upper())
    print('-' * (len(texto) + 1), '\n')

def ex1():
    titulo('Ex1 - Fruta mais vendido')
    qMacas = int(input('Digite a quantidade de maçãs vendidas: '))
    qBananas = int(input('Digite a quantidade de bananas vendidas: '))
    if qMacas > qBananas: print(f'As maçãs tiveram mais vendas.') 
    elif qBananas > qMacas: print(f'As bananas tiveram mais vendas.')
    else: print('\nA quantidade das duas frutas vendidas foi a mesma.')
    print()

def ex2():
    titulo('Ex2 - Total de dias no projeto')
    a = int(input('Informe os dias para a atividade A: '))
    b = int(input('Informe os dias para a atividade B: '))
    c = int(input('Informe os dias para a atividade C: '))
    print()

    if (a > 0 and b > 0 and c > 0): tot = a + b + c; print(f'Total de dias do projeto: {tot}')
    else: print('Erro: Os dias não podem ser negativos.')
    print()

def ex3():
    titulo('Ex3 - Alerta de temperatura')
    print('Alerta! - Temperatura acima do limite recomendado.') if float(input('Digite a temperatura atual: ')) > 25 else print('Temperatura dentro do limite recomendado.')
    print()

def ex4():
    titulo('Ex4 - Imc')
    peso = float(input('Digite seu peso (kg): '))
    alt = float(input('Digite sua altura (m): '))
    imc = peso / (alt ** 2)
    print()

    if imc < 18.5: print(f'IMC: {imc:4.2f} - Abaixo do peso: IMC abaixo de 18,5')
    elif 18.5 <= imc <= 25: print(f'IMC: {imc:4.2f} - Peso normal: IMC de 18,5 até 25')
    else: print(f'IMC: {imc:4.2f} - Acima do peso: IMC acima de 25')
    print()

def ex5():
    titulo('Ex5 - Controle de gastos')
    orcamento = 3000; print(f'Orçamento: {orcamento}')
    despesas = float(input('Digite o total de despesas do mês(R$): '))
    saldo = orcamento - despesas
    print(f"\nOs gastos estão dentro do orçamento. \nSaldo atual: R$: {saldo:.2f}") if despesas <= orcamento else print(f'\nAtenção! - Você ultrapassou o limite do orçamento. \nSaldo atual: R$: {saldo:.2f}')
    print()

def ex6():
    titulo('Ex6 - Controle de entrada de funcionários')
    print('Acesso Liberado!') if 8 <= int(input('Horário atual (24): ')) <= 18 else print('Acesso Negado!')
    print()

def ex7():
    titulo('Ex7 - Nota média')

    try:
        n1 = float(input('Digite a primeira nota: '))
        n2 = float(input('Digite a segunda nota: '))
        n3 = float(input('Digite a terceira nota: '))
        media = (n1 + n2 + n3) / 3
        print()

        if media >= 7: print(f'Média: {media:.2f} - Aprovado')
        elif 5 <= media < 7: print(f'Média: {media:.2f} - Recuperação')
        else: print(f'Média: {media:.2f} - Reprovado')
    except Exception as e: print(f'Erro: {e}')
    print()

def ex8():
    titulo('Ex8 - Valor do pedágio')
    dis = int(input('Digite a distância percorrida (em km): '))
    print()

    if dis <= 100: print('Valor do pedágio: R$: 10,00')
    elif 100 < dis <= 250: print('Valor do pedágio: R$: 20,00')
    else: print('Valor do pedágio: R$: 250,00')

    print()

def ex9():
    titulo('Ex9 - Verificador de pariedade')
    num = int(input('Digite um número inteiro: '))
    print('O número é par. \n') if num % 2 == 0 else print('O número é ímpar. \n')

def ex10():
    titulo('Ex10 - Análise de empréstimo')
    renMin = 2000
    renda = float(input('Digite o valor da sua renda mensal: '))
    parcela = float(input('Digite o valor desejado da parcela: '))
    print()

    if renda > 2000 and parcela <= 0.3 * renda: print('Empréstimo Aprovado! ')
    elif renda < 2000: print(f'Empréstimo Negado: Renda insuficiente.')
    else: print(f'Empréstimo Negado: Parcela acima de 30% da renda.')


ex10()