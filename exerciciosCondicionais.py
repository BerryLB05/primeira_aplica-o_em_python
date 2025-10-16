#Exercicio 1

macas = int(input("Digite a quantidade de maçãs vendidas"))
bananas = int(("Digite a quantidade de maçãs vendidas"))

if macas > bananas:
    print('As maçãs tiveram mais vendas: ')
elif bananas > macas:
    print('As bananas tiveram mais vendas: ')
else:
    print('As vendas foram iguais')    

#Exercicio 2

atividade_a = input('Informa os dias para a atividade A: ')
atividade_b = input('Informa os dias para a atividade B: ')
atividade_c = input('Informa os dias para a atividade C: ')

if (atividade_a > 0 and atividade_b > 0 and atividade_c > 0):
    tempo_total = atividade_a + atividade_b + atividade_c
    print(f"O tempo total do projeto é de {tempo_total} dias.")
else:
    print("Erro: Os dias não podem ser negativos")

#Exercicio 3

temperatura_atual = input(int("Digite a temperatura atual: "))

if temperatura_atual <= 25:
    print('A temperatura está controlada')
elif temperatura_atual > 25:
    print('Alerta! Temperatura acima do limite permitido')

#Exercicio 4

peso = float(input("Digite seu peso (kg): "))
altura = float(input("Digite sua altura (m): "))

imc = peso / (altura ** 2)
print(f"Seu IMC é: {imc:.2f}")

if imc < 18.5:
    print("Você está abaixo do peso.")
elif imc < 25:
    print("Você está com peso normal.")
else:
    print("Você está acima do peso.")

#Exercicio 5

limite = 3000.0
total_de_despesas = float(input('Digite o total de despesas do mês (R$): '))

if total_de_despesas > 3000:
    print('Atenção! Você ultrapassou o limite do orçamento')
else:
    print('Seus gastos estão dentro do limite estabelecido')    

#Exercicio 6

hora_atual = int(input('Digite a hora atual (formato 24 horas): '))

if hora_atual <= 8 or hora_atual > 18:
    print('Acesso negado')
else:
    print('Acesso permitido')    

#Exercicio 7

nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
nota3 = float(input('Digite a terceira nota: '))
media = (nota1 + nota2 + nota3) / 3 

if media >= 7:
    print("Aprovado")
elif 5 <= media < 7:
    print('Recuperação')
else:
    print('Reprovado')    

#Exercicio 8

distancia = float(input('Digite a distância percorrida (em km): '))

if distancia <= 100:
    print('Valor do pedágio: R$10,00')
elif  100 < distancia <= 200:
    print('Valor do pedágio: R$20,00')   
else:
    print('Valor do pedágio: R$30,00')     

#Exercicio 9

numero = int(input("Digite um número inteiro: "))

if numero % 2 == 0:
    print("O número é par.")
else:
    print("O número é ímpar.")

#Exercicio 10

renda = float(input("Digite o valor da sua renda mensal: "))
parcela = float(input("Digite o valor da parcela desejada: "))

if renda > 2000 and parcela <= 0.3 * renda:
    print("Empréstimo aprovado!")
elif renda <= 2000:
    print("Empréstimo negado: renda insuficiente.")
else:
    print("Empréstimo negado: parcela acima de 30% da renda.")

#Exercicio 11 - laços for e while

clientes = ['João','Maria','Carlos','Ana','Beatriz']

for cliente in clientes: 
    print(cliente)

#Exercicio 12

contador = 0

while contador < 10:
    print("Processando dados...")
    contador += 1    

#Exercicio 13

for i in range(5):
    print("Bem-vindo ao Buscante!")  

#Exercicio 14

valores = [10, 20, 30, 40, 50]    

soma = 0

for valor in valores:
    soma += numero

print(f'A soma total das receitas é: {soma}')

#Exercicio 15

projetos = ["website", "jogo", "análise de dados", None, "aplicativo móvel"]

for projeto in projetos:
    if projeto is None:
        print('Projeto ausente')
    else:
        print(projeto)    

#Exercicio 16

livros = ["1984", "Dom Casmurro", "O Pequeno Príncipe", "O Hobbit", "Orgulho e Preconceito"]

for livro in livros:
    if livro == "O Hobbit":
        print(f"Livro encontrado: {livro}")
        break

#Exercicio 17

estoque = 5

while estoque > 0:
    estoque -= 1 
    print(f"Venda realizada! Estoque restante: {estoque}")

print("Estoque esgotado")

#Exercicio 18

for segundos in range(10, 0, -1):  
    if segundos % 2 == 0: 
        print(f"Faltam apenas {segundos} segundos - Não perca essa oportunidade!")
    else: 
        print(f"A contagem continua: {segundos} segundos restantes.")

print("Aproveite a promoção agora!")

#Exercicio 19

livros = [
    {"nome": "1984", "estoque": 5},
    {"nome": "Dom Casmurro", "estoque": 0},
    {"nome": "O Pequeno Príncipe", "estoque": 3},
    {"nome": "O Hobbit", "estoque": 0},
    {"nome": "Orgulho e Preconceito", "estoque": 2}
]

for livro in livros:
    if livro["estoque"] == 0:
        continue
    print(f"Livro disponível: {livro['nome']}") 

#Exercicio 20

while True:
    nome_usuario = input("Digite seu nome de usuário: ")
    senha = input("Digite sua senha: ")

    if len(nome_usuario) < 5:
        print("O nome de usuário deve ter pelo menos 5 caracteres.")
        continue

    if len(senha) < 8:
        print("A senha deve ter pelo menos 8 caracteres.")
        continue

    print("Cadastro realizado com sucesso!")
    break

#Exercicio 21 - Funções

def calcular_idade(ano_nascimento, ano_atual): 
    return ano_atual - ano_nascimento 
 
nascimento = int(input("Digite o ano de nascimento: ")) 
atual = int(input("Digite o ano atual: ")) 
idade = calcular_idade(nascimento, atual) 
print(f"A idade é {idade} anos.") 

#Exercicio 22

def contar_caracteres(palavra): 
    return len(palavra) 
 
texto = input("Digite uma palavra: ") 
print(f"Essa palavra tem {contar_caracteres(texto)} caracteres.") 

#Exercicio 23

def saudacao(hora): 
    if hora < 12: 
        return "Bom dia!" 
    elif hora < 18: 
        return "Boa tarde!" 
    else: 
        return "Boa noite!" 
 
hora_atual = int(input("Digite a hora atual (0-23): ")) 
print(saudacao(hora_atual)) 

#Exercicio 24

def converter_telefones(lista):  

   return [int(telefone) for telefone in lista] 

def verifica_tipos(lista):  

   for num in lista:  

       if not isinstance(num, int):  

           return "Erro na conversão."  

   return "Todos os números foram convertidos corretamente!" 

telefones = ["11987654321", "21912345678", "31987654321", "11911223344"] 

telefones_convertidos = converter_telefones(telefones) 

print(verifica_tipos(telefones_convertidos))     

#Exercicio 25

valores = input("Digite os valores das vendas: ").split() 
total = sum(map(float, valores)) 
print(f"O total de vendas foi: {total}")

#Exercicio 26

numeros = input("Digite os números separados por espaço: ").split() 
pares = filter(lambda x: int(x) % 2 == 0, numeros) 
print("Números pares:", " ".join(pares)) 

#Exercicio 27

produtos = input("Digite os produtos separados por vírgula: ").split(",") 
precos = input("Digite os preços separados por vírgula: ").split(",") 
 
for produto, preco in zip(produtos, precos): 
    print(f"{produto.strip()}: {preco.strip()}") 

#Exercicio 28

soma = lambda x, y: x + y 

subtrai = lambda x, y: x - y 

multiplica = lambda x, y: x * y 

divide = lambda x, y: x / y if y != 0 else "Erro: Divisão por zero" 

x = float(input("Digite o primeiro número: ")) 

y = float(input("Digite o segundo número: ")) 

operacao = input("Escolha a operação (| + | - | * | / |): ") 
 
if operacao == '+': 
    print(f"O resultado é: {soma(x, y)}") 
elif operacao == '-': 
    print(f"O resultado é: {subtrai(x, y)}") 
elif operacao == '*': 
    print(f"O resultado é: {multiplica(x, y)}") 
elif operacao == '/': 
    print(f"O resultado é: {divide(x, y)}") 
else: 
    print("Operação inválida") 

#Exercicio 29

def criar_desconto(porcentagem):  

   def calcular_preco(valor):  

       return valor - (valor * (porcentagem / 100))  

   return calcular_preco 

desconto = float(input("Digite a porcentagem de desconto: "))  

calcular_preco_final = criar_desconto(desconto) 

valor = float(input("Digite o valor da compra: "))  

print(f"Preço final com desconto: {calcular_preco_final(valor)}") 

#Exercicio 30

def soma_recursiva(n): 
    if n == 1: 
        return 1 
    return n + soma_recursiva(n - 1) 
 
numero = int(input("Digite um número: ")) 
print(f"A soma de 1 a {numero} é: {soma_recursiva(numero)}") 

