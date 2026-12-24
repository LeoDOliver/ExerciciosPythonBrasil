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
def soma_imposto(taxa_imposto, custo):
    custo = custo + (custo*taxa)/100
    return custo

custo = int(input("Digite o custo do produto: "))
taxa_imposto = int(input("Digite a porcentagem da taxa do imposto: "))
custo_total = soma_imposto(taxa_imposto, custo)
print(f"O custo total do produto é {custo_total}")

"""Exercício 06
Faça um programa que converta a notação de 24 horas para a notação de 12 horas. Por exemplo, o programa deve converter 14:25 em 2:25 P.M.
A entrada é dada em dois inteiros. 
Deve haver pelo menos duas funções: uma para fazer a conversão e uma para a saída. Registre a informação A.M./P.M. como um valor ‘A’ para A.M. e ‘P’ para P.M.

Assim, a função para efetuar as conversões terá um parâmetro formal para registrar se é A.M. ou P.M. 
Inclua um loop que permita que o usuário repita esse cálculo para novos valores de entrada todas às vezes que desejar."""

def converter_horas(hora):
    hora = hora - 12
    return hora

hora = int(input("Digite a hora: "))
minutos = int(input("Digite os minutos: "))

if hora < 12:
  print(f"{hora}:{minutos} AM")
else:
  hora_correta = converter_horas(hora)
  print(f"{hora_correta}:{minutos} PM")

"""Exercício 07
Faça um programa que use a função valor_pagamento para determinar o valor a ser pago por uma prestação de uma conta. 
O programa deverá solicitar ao usuário o valor da prestação e o número de dias em atraso e passar estes valores para a função valor_pagamento, 
que calculará o valor a ser pago e devolverá este valor ao programa que a chamou. O programa deverá então exibir o valor a ser pago na tela. Após a execução, 
o programa deverá voltar a pedir outro valor de prestação e assim continuar até que seja informado um valor igual a zero para a prestação. 
Neste momento, o programa deverá ser encerrado, exibindo o relatório do dia, que conterá a quantidade e o valor total de prestações pagas no dia. 
O cálculo do valor a ser pago é feito da seguinte forma. Para pagamentos sem atraso, cobrar o valor da prestação. 
Quando houver atraso, cobrar 3% de multa, mais 0,1% de juros por dia de atraso."""

"""Exercício 08
Faça uma função que informe a quantidade de dígitos de um determinado número inteiro informado."""

def num_digitos(n):
  digitos = len(str(n))
  return digitos

n = int(input("Informe o número inteiro: "))
resultado = num_digitos(n)
print(f"O número de digitos é igual a {resultado}")

"""Exercício 09
Reverso do número. Faça uma função que retorne o reverso de um número inteiro informado. Por exemplo: 127 -> 721."""

def reverter_num(num):
    aux = str(num)
    aux = aux[::-1]
    return aux

num = int(input("Digite um número: "))
reverso = reverter_num(num)
print(f"O número invertido é {reverso}")

"""Exercício 10
Jogo de Craps. Faça um programa que implemente um jogo de Craps. O jogador lança um par de dados, obtendo um valor entre 2 e 12. 
Se, na primeira jogada, você tirar 7 ou 11, você um "natural" e ganhou. Se você tirar 2, 3 ou 12 na primeira jogada, isto é chamado de "craps" e você perdeu. 
Se, na primeira jogada, você fez um 4, 5, 6, 8, 9 ou 10,este é seu "Ponto". Seu objetivo agora é continuar jogando os dados até tirar este número novamente. 
Você perde, no entanto, se tirar um 7 antes de tirar este Ponto novamente."""

"""Exercício 11
Data com mês por extenso. Construa uma função que receba uma data no formato DD/MM/AAAA e devolva uma string no formato D de mes_por_extenso de AAAA. 
Opcionalmente, valide a data e retorne None caso a data seja inválida."""



