# Calculadora simples feita em Python
# Projeto para praticar input, operações matemáticas e condicionais

n1 = int(input('Digite um numero: '))
n2 = int(input('Digite outro numero: '))
op = input('Digite a operação: ')

s = n1 + n2
su = n1 - n2
m = n1 * n2
d = n1 / n2

if (op == '+'):
    print(f'A soma de {n1} e {n2} é: {s}')
elif (op == '-'):
    print(f'A subtração de {n1} e {n2} é: {su}')
elif (op == '*'):
    print(f'A multiplicação de {n1} e {n2} é: {m}')
elif (op == '/'):
    print(f'A divisão de {n1} e {n2} é: {d}')
else:
    print('Operação Inválida.')
