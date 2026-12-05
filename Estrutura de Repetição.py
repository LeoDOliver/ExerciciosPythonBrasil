"""Exercício 1

Faça um programa que peça uma nota, entre zero e dez. Mostre uma mensagem caso o valor seja inválido e continue pedindo até que o usuário informe um valor válido.
"""

nota = int(input("Digite um nota entre 0 e 10: "))
while True:
    if nota > 10 or nota < 0:
        nota = int(input("Digite um nota entre 0 e 10: "))
    else:
        break

print(f"Nota aceita: {nota}")
  

"""Exercício 2 - Faça um programa que leia um nome de usuário e a sua senha e não aceite a senha igual ao nome do usuário, mostrando uma mensagem de erro e voltando a pedir as informações.
"""

username = input("Digite o nome de usuário: ")
senha =  input("Digite a senha: ")

while True:
    if username == senha:
        print("Nome de usuário e senha não podem ser iguais!")
        username = input("Digite o nome de usuário: ")
        senha =  input("Digite a senha: ")
    else:
        print("Credencais aceitas")
        break

"""Exercício 03 - Faça um programa que leia e valide as seguintes informações:

    Nome: maior que 3 caracteres;
    Idade: entre 0 e 150;
    Salário: maior que zero;
    Estado Civil: 's', 'c', 'v', 'd';
"""

nome = input("Digite o seu nome: ")
idade = int(input("Digite sua idade: "))
salario = float(input("Digite o seu salário: "))
estado_civil = input("Digite seu estado civil - s, c, v ou d:")

cont = True
while True:
    if len(nome) <= 3:
        cont = False
    
    if idade < 0 or idade > 150:
        cont = False
    
    if salario < 0:
        cont =  False

    if estado_civil not in 'scvd':
        cont =  False

    if cont == False:
        print("Informações invalidas, redigite!")
        nome = input("Digite o seu nome: ")
        idade = int(input("Digite sua idade: "))
        salario = float(input("Digite o seu salário: "))
        estado_civil = input("Digite seu estado civil - s, c, v ou d:")
        continue
    else:
        break

"""Exercício 04 - Supondo que a população de um país A seja da ordem de 80_000 habitantes com uma taxa anual de crescimento de 3% e que a população de B seja 200_000 habitantes com uma taxa de crescimento de 1.5%. 
Faça um programa que calcule e escreva o número de anos necessários para que a população do país A ultrapasse ou iguale a população do país B, mantidas as taxas de crescimento."""


pop_A = 80000   
pop_B = 200000

anos = 0 
while pop_A < pop_B:
    pop_A += (pop_A)*(0.03)
    pop_B += (pop_B)*(0.015)
    anos +=1

print(f"A população do país A superou a população do país B depois de {anos} anos.")


"""Exercício 5
Altere o programa anterior permitindo ao usuário informar as populações e as taxas de crescimento iniciais. Valide a entrada e permita repetir a operação."""

pop_a = int(input("Digite a população A: "))
pop_b = int(input("Digite a população B: "))
taxa_a = float(input("Digite a taxa de crescimento de A: "))
taxa_b = float(input("Digite a taxa de crescimento de B: "))


anos = 0 
if pop_a < pop_b:
    while pop_a < pop_b:
        pop_a += (pop_a)*(taxa_a)
        pop_b += (pop_b)*(taxa_b)
        anos +=1

    print(f"A população do país A superou a população do país B depois de {anos} anos.")

else:
    while pop_b < pop_a:
        pop_a += (pop_a)*(taxa_a)
        pop_b += (pop_b)*(taxa_b)
        anos +=1

    print(f"A população do país B superou a população do país A depois de {anos} anos.")


"""Exercício 6
Faça um programa que imprima na tela os números de 1 a 20, um abaixo do outro. Depois modifique o programa para que ele mostre os números um ao lado do outro."""

for i in range(1,21):
    print(f"{i}\n")
    
