import os
      # Quebra de linha com 3x aspas duplas
#---------------------------------------------------------------------------------------

print('''
      
░█████╗░██╗░░░░░██╗░░░██╗██████╗░░█████╗░
██╔══██╗██║░░░░░██║░░░██║██╔══██╗██╔══██╗
███████║██║░░░░░██║░░░██║██████╔╝███████║
██╔══██║██║░░░░░██║░░░██║██╔══██╗██╔══██║
██║░░██║███████╗╚██████╔╝██║░░██║██║░░██║
╚═╝░░╚═╝╚══════╝░╚═════╝░╚═╝░░╚═╝╚═╝░░╚═╝
      ''')



      # Criação das Variáveis
#---------------------------------------------------------------------------------------

nome = 'Jefferson'
idade = 24
#---------------------------------------------------------------------------------------

      # - INTERPOLAÇÃO DE STRINGS
#---------------------------------------------------------------------------------------
      
print('- INTERPOLAÇÃO DE STRINGS -\n')

# Abordagem mais simples
print('Meu nome é',nome,'e tenho',idade,'anos.')

# Abordagem do f-string
print(f'Meu nome é {nome} e tenho {idade} anos.')

# Abordagem do .format()
print('Meu nome é {} e tenho {} anos.'.format(nome,idade))

# Abordagem da % (Formatação de String Antiga - Python 2)
print('Meu nome é %s e tenho %i anos.'%(nome,idade))
#---------------------------------------------------------------------------------------

      # - QUEBRA DE LINHA
#---------------------------------------------------------------------------------------
# Para imprimir a palavra ‘ALURA’ com cada letra em cada linha com a função print utilizando o parâmetro sep para especificar o separador entre os argumentos da seguinte forma:

print('', '- QUEBRA DE LINHA - ', '', sep='\n')
print('A','L','U','R','A', '', sep='\n')
#---------------------------------------------------------------------------------------

      # - IMPRIMIR UM VALOR ARREDONDADO
#---------------------------------------------------------------------------------------

print('- ARREDONDANDO VALORES - \n')

pi = 3.14159

# Abordagem de f-string
print(f'O valor arredondado de pi é: {pi:.2f}')

# Abordagem de .format()
print('O valor arredondado de pi é: {:.2f}'.format(pi))

# Utilizando a função round()
print('O valor arredondado de pi é:', round(pi, 2), '\n')
#---------------------------------------------------------------------------------------

      # - PRINT TYPE
#---------------------------------------------------------------------------------------

print(type(nome))
print(type(idade))
print(type(str(idade)), '\n')
fechar = input('Digite uma tecla para finalizar. \n')
os.system('cls')
#------------i---------------------------------------------------------------------------