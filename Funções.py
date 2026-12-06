"""Exercício 01
Faça um programa para imprimir:

1
2   2
3   3   3
.....
n   n   n   n   n   n  ... n
para um n informado pelo usuário. Use uma função que receba um valor n inteiro e imprima até a n-ésima linha."""

def impressaon(n):
  for i in range(1,n+1):
    aux = str(i) + " "
    print(aux * i)

n = int(input("Digite n: "))
impressaon(n)

"""Exercício 02
Faça um programa para imprimir:

1
1   2
1   2   3
.....
1   2   3   ...  n
Para um n informado pelo usuário. Use uma função que receba um valor n inteiro, imprima até a n-ésima linha."""

def impressao2(n):
  for i in range(1, n+1):
    if i == 1:
      print(1)
    else:
      for j in range(1,i+1):
        aux = str(j) + ""
      print(aux)

n = int(input("Digite n: "))
impressao2(n)
#Corrigir impressão


"""Exercício 03
Faça um programa, com uma função que necessite de três argumentos, e que forneça a soma desses três argumentos."""

def soma(n1,n2,n3):
  soma = n1 + n2 + n3
  return soma

n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
n3 = int(input("Digite o terceiro número: "))


resultado = soma(n1,n2,n3)
print(resultado)

"""Exercício 04
Faça um programa, com uma função que necessite de um argumento. A função retorna o valor de caractere P, se seu argumento for positivo, e N, se seu argumento for zero ou negativo."""

def arg_p_n(num):
  if num > 0:
    print("P")
  elif num < 0:
    print("N")

num = float(input("Digite um número: "))
arg_p_n(num)

"""Exercício 05
Faça um programa com uma função chamada soma_imposto. A função possui dois parâmetros formais: taxa_imposto, 
que é a quantia de imposto sobre vendas expressas em porcentagem, e custo, que é o custo de um item antes do imposto. 
A função "altera" o valor de custo para incluir o imposto sobre vendas.
"""
"""Exercício 06
Faça um programa que converta a notação de 24 horas para a notação de 12 horas. Por exemplo, o programa deve converter 14:25 em 2:25 P.M.
A entrada é dada em dois inteiros. 
Deve haver pelo menos duas funções: uma para fazer a conversão e uma para a saída. Registre a informação A.M./P.M. como um valor ‘A’ para A.M. e ‘P’ para P.M.

Assim, a função para efetuar as conversões terá um parâmetro formal para registrar se é A.M. ou P.M. 
Inclua um loop que permita que o usuário repita esse cálculo para novos valores de entrada todas às vezes que desejar."""

