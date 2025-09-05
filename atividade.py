# Atividade 1 - Número par ou ímpar
print("🎯 ATIVIDADE 1 🎯")

# pede um número ao usuário
numero = int(input("Digite um número: "))

# verifica se é par ou ímpar
if numero % 2 == 0:
    print(f"O número {numero} é PAR.")
else:
    print(f"O número {numero} é ÍMPAR.")

print("--------------------------------------------------------------------------------------------")

# Atividade 2 - Maioridade
print("🎯 ATIVIDADE 2 🎯")

Idade = int(input("Digite sua idade: "))

if Idade >= 18:
    print("Maior de idade 🔞")

else:
    print("Menor de idade 👦🏻")

print("--------------------------------------------------------------------------------------------")

# Atividade 3 - Nota escolar 
print("🎯 ATIVIDADE 3 🎯")

nome = input("Digite seu nome: ")
nota1 = float(input("digite sua primeira nota: "))
nota2 = float(input("digite sua segunda nota: "))
nota3 = float(input("digite sua terceira nota: "))
media = (nota1 + nota2 + nota3) / 3 
print("--------------------------------------------------------------------------------------------")
print (f"O nome do aluno é: {nome}")
print (f"A média do aluno é: {media}")

if media > 7:
    print("O aluno está APROVADO ✅")

elif media > 4:
    print("O aluno está em RECUPERAÇÃO ⚠️")

else:
    print("O aluno está REPROVADO ❌")

print("--------------------------------------------------------------------------------------------")    

# Atividade 4 - Login simples
print("🎯 ATIVIDADE 4 🎯")

Usuario = input("Digite seu usuario:  ")
Senha = input("Digite sua senha:  ")
if Usuario == "admin" and Senha == "1234":
    print("✅ Logado com sucesso, seja bem vindo novamente ✅")

else: 
    print("❌ Usuario ou Senha incorretas, Por favor tentar novamente ❌")

print("--------------------------------------------------------------------------------------------")       

# Atividade com (FOR)
print("🎯 CONTAGEM 🎯")

print("Contagem de 1 a 10:")
for i in range(1, 11):
    print(i)
print("--------------------------------------------------------------------------------------------")    

# Atividade com (FOR)
print("🎯 TABUADA 🎯")

print("\nTabuada")
numero = int(input("Digite um número para ver a tabuada: "))
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")

print("--------------------------------------------------------------------------------------------")    

# Atividade com (FOR)
print("🎯 SOMA 🎯")
soma = 0
for i in range(1, 101):
    soma += i
print(f"\nA soma dos números de 1 a 100 é: {soma}")

print("--------------------------------------------------------------------------------------------")    

# Atividade com (FOR)
print("🎯 NUMEROS PARES 🎯")
print("\nNúmeros pares de 1 a 50:")
for i in range(1, 51):
    if i % 2 == 0:
        print(i)

print("--------------------------------------------------------------------------------------------")    

# Atividade mista (IF + FOR)
print("🎯 NUMEROS POSITIVOS E NEGATIVOS 🎯")

positivos = 0
negativos = 0
zeros = 0

print("Digite 5 números: ")

for i in range(5):
    numero = int(input(f"Digite o {i+1}º número: "))
    if numero > 0:
        positivos += 1
    elif numero < 0:
        negativos += 1
    else:
        zeros += 1

print(f"\nResultado:")
print(f"Positivos: {positivos}")
print(f"Negativos: {negativos}")
print(f"Zeros: {zeros}")

print("--------------------------------------------------------------------------------------------") 

# Atividade mista (IF + FOR)
print("🎯 ADIVINHAÇÃO SIMPLES 🎯")
import random

numero_sorteado = random.randint(1, 10)
acertou = False

print("\nJogo da adivinhação! (Número de 1 a 10)")
for tentativa in range(1, 4):  # 3 tentativas
    chute = int(input(f"Tentativa {tentativa}: Digite seu número: "))
    if chute == numero_sorteado:
        print("🎉 Parabéns! Você acertou!")
        acertou = True
        break
    else:
        print("❌ Errou!")

if not acertou:
    print(f"\nFim de jogo! O número era {numero_sorteado}.")