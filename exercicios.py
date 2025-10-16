#Exercicio 1
print('Python na Escola de programação da Alura')

#Exercicio 2
nome = 'Leonardo'
idade = '23'

print(f'Meu nome é {nome} e tenho {idade} anos')

#Exercicio 3
print('A')
print('L')
print('U')
print('R')
print('A')

#Exercicio 4
pi = 3.14159

print(f'O valor arredondado de pi é: {pi:.2f}')

#Exercicio 5

def par_ou_impar():
    inserir_numero = int(input('Escolha um número'))

    if inserir_numero % 2 == 0:
        print('O número é par.')
    else:
        print('O número é ímpar.')    

#Exercicio 6

    idade = int(input('Digite sua idade: '))

if 0 < idade <= 12:
        print("Criança")
elif 13 <= idade >= 18:
        print('Adolescente')
else: idade >= 18
print('Adulto')    

#Exercicio 7

usuario_correto = 'alura'
senha_correta = '12345'

usuario = input('Digite o nome do usuário: ')
senha = input('Digite a senha: ')

if usuario == usuario_correto and senha == senha_correta:
    print('Login bem sucedido!')
else: 
    print("Credenciais inválidas. Tente novamente.")      

#Exercicio 8

x = float(input("Digite a coordenada x: "))
y = float(input("Digite a coordenada y: "))

if x > 0 and y > 0:
    print("O ponto está no primeiro quadrante.")
elif x < 0 and y > 0:
    print("O ponto está no segundo quadrante.")
elif x < 0 and y < 0:
    print("O ponto está no terceiro quadrante.")
elif x > 0 and y < 0:
    print("O ponto está no quarto quadrante.")
else:
    print("O ponto está sobre um eixo ou na origem.")
    
#Exercicio 9     

numeros = [1,2,3,4,5,6,7,8,9,10]
nomes = ['Leo', 'Samuel', 'Matheus', 'Pedro']
anos = [2002, 2025]

#Exercicio 10

numeros = [1,2,3,4,5,6,7,8,9,10]
for numero in numeros:
     print(f'{numero}.')

#Exercicio 11

soma_impares = 0
for i in range(1, 11, 2):
    soma_impares += i
print(soma_impares)       

#Exercicio 12

for i in range(10, 0, -1):
    print(i)

#Exercicio 13
    
numero_tabuada = int(input("Digite um número para a tabuada: "))
for i in range(1, 11):
    resultado = numero_tabuada * i
    print(f"{numero_tabuada} x {i} = {resultado}")    

#Exercicio 14
    
lista_numeros = [10, 5, 8, 3, 7]
soma = 0

try:
    for numero in lista_numeros:
        soma += numero
    print(f"Soma dos elementos: {soma}")
except Exception as e:
    print(f"Ocorreu um erro: {e}")

#Exercicio 15

lista_valores = [15, 20, 25, 30]
soma_valores = 0

try:
    for valor in lista_valores:
        soma_valores += valor
    media = soma_valores / len(lista_valores)
    print(f"Média dos valores: {media}")
except ZeroDivisionError:
    print("A lista está vazia, não é possível calcular a média.")
except Exception as e:
    print(f"Ocorreu um erro: {e}")