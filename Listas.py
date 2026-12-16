"""Exercício 01
Faça um programa que leia um vetor de 5 números inteiros e mostre-os."""

num_int = []

for i in range(1,6):
    aux = int(input("Digite o número inteiro: "))
    num_int.append(aux)
    
print(num_int)

"""Exercício 02
Faça um programa que leia um vetor de 10 números reais e mostre-os na ordem inversa."""
num = []
cont = 0 
while cont < 10:
    aux = int(input('Digite um número: '))
    num.append(aux)
    print("Número adicionado!")
    cont += 1
    
for i in range(9,-1, -1):
    print(num[i])

"""Exercício 03
Faça um programa que leia 4 notas, mostre as notas e a média na tela."""

notas = []

cont = 0 
while cont < 4:
    aux = float(input("Digite a nota: "))
    notas.append()
    cont += 1
    
media = 0
for i in range(0,4):
    media = media + notas[i]
    
print("As notas foram", notas,"e a media foi", media/4)
