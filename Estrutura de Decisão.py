#01 - Faça um programa que peça dois números e imprima o maior deles.

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

if num1 > num2:
  print(f"{num1} é maior do que {num2}")
elif num2 > num1:
  print("{num2} é maior do que {num1}")
else:
  print("Os números digitados são iguais")




#02 - Faça um programa que peça um valor e mostre na tela se o valor é positivo ou negativo.

num = int(input("Digite o número: "))

if num < 0:
    print("Número negativo")
elif num > 0:
    print("Número positivo")
else:
    print("O número digitado é 0, ou seja, nulo.")

#03 - Exercício 03

#Faça um programa que verifique se uma letra digitada é "F" ou "M". Conforme a letra escrever:

#    F - Feminino
#    M - Masculino
#    Sexo Inválido.

sexo = input("Digite o sexo:")

if sexo.upper() == "F":
  print("F - Feminino")
elif sexo.upper == "M":
  print("M - Masculino")
else:
  print("Sexo Inválido.")


#Exercício 04 - Faça um programa que verifique se uma letra digitada é vogal ou consoante.

letra = input("Digite uma letra: ")

if letra.lower() in "aeiou":
  print("Vogal")
else:
  print("Consoante")




#Exercício 05 - Faça um programa para a leitura de duas notas parciais de um aluno. O programa deve calcular a média alcançada por aluno e apresentar:

""" A mensagem "Aprovado", se a média alcançada for maior ou igual a sete;
    A mensagem "Reprovado", se a média for menor do que sete;
    A mensagem "Aprovado com Distinção", se a média for igual a dez."""

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1 + nota2)/2

if media == 10:
  print("Aprovado com Distinção")
elif media > 7 and media < 10:
  print("Aprovado")
elif media < 7 and media > 0:
  print("Reprovado")
else:
  print("As notas informadas geraram um valor invalido.")



#Exercício 06 - Faça um programa que leia três números e mostre o maior deles:

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
num3 = int(input("Digite o terceiro número: "))

if num1 > num2 and num1 > num3:
  print(f"{num1} é o maior.")
elif num2 > num1 and num2 > num3:
  print(f"{num2} é o maior.")
elif num3 > num1 and num3 > num2:
  print(f"{num3} é o maior.")
else:
    if num1 == num2 and num1 > num3:
        print(f"Os dois primeiros números são iguais e maior que {num3}")
    elif num1 == num3 and num1 > num2:
        print(f"O primeiro e o terceiro número são iguais e maior que {num2}")
    elif num2 == num3 and num2 > num1:
        print(f"Os dois últimos números são iguais e maior que {num1}")
    else:
        print("Os números informados são iguais.")


#Exercício 07 - Faça um programa que leia três números e mostre o maior e o menor deles:

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
num3 = int(input("Digite o terceiro número: "))

if num1 > num2 and num1 > num3:
  print(f"{num1} é o maior")
  if num2 > num3:
    print(f"{num3} é o menor")
  else:
    print(f"{num2} é o menor")
elif num2 > num1 and num2 > num3:
  print(f"{num2} é o maior")
  if num1 > num3:
    print(f"{num3} é o menor")
  else:
    print(f"{num1} é o menor")
elif num3 > num1 and num3 > num2:
  print(f"{num3} é o maior")
  if num1 > num2:
    print(f"{num2} é o menor")
  else:
    print(f"{num1} é o menor")


#Exercício 08 - Faça um programa que pergunte o preço de três produtos e informe qual produto você deve comprar, sabendo que a decisão é sempre pelo mais barato:

prod1 = float(input("Digite o preço do primeiro produto: "))
prod2 = float(input("Digite o preço do segundo produto: "))
prod3 = float(input("Digite o preço do terceiro produto: "))

if prod1 == prod2 and prod1 == prod3:
  print("Os três produtos tem preços iguais"))
elif prod1 < prod2 and prod1 < prod3:
  print("O primeiro produto é o mais barato")
elif prod2 < prod1 and prod2 < prod3:
  print("O segundo produto é o mais barato")
elif prod3 < prod1 and prod3 < prod2:
  print("O terceiro produto é o mais barato")
else:
  if prod1 == prod2:
    if prod1 < prod3:
      print("O primeiro e o segundo produtos tem o mesmo preço e ambos são mais barato que o terceiro produto.")
    else:
      print("O terceiro produto é o mais barato")
  elif prod1 == prod3:
    if prod1 < prod2:
      print("O primeiro e o terceiro produtos tem o mesmo preço e ambos são mais barato que o segundo produto.")
    else:
      print("O segundo produto é o mais barato")
  else:
    if prod2 < prod1:
      print("O segundo e terceiro produto são mais baratos que o primeiro produto")
    else:
      print("O primeiro produto é mais barato")
    
#Exercício 09 -Faça um programa que leia três números e mostre-os em ordem decrescente:

"""Exercício 10

Faça um programa que pergunte em que turno você estuda. Peça para digitar:

    M - Matutino
    V - Vespertino
    N - Noturno.

Imprima a mensagem "Bom Dia!", "Boa Tarde!" ou "Boa Noite!" ou "Valor Inválido!", conforme o caso."""

turno = input("Em qual turno você estuda - \nM (Matutino)\nV (Vespertino)\nN (Noturno)\nDigite: ")

if turno.upper() == "M":
    print("Bom dia!")
elif turno.upper() == "V":
    print("Boa tarde!")
elif turno.upper() == "N":
    print("Boa noite!")
else:
    print("Valor Inválido!")

"""
Exercício 11 - As Organizações Tabajara resolveram dar um aumento de salário aos seus colaboradores e lhe contrataram para desenvolver o programa que calculará os reajustes. 
Faça um programa que recebe o salário de um colaborador e o reajuste segundo o seguinte critério, baseado no salário atual:

    salários até R$ 280,00 (incluindo) : aumento de 20%
    salários entre R$ 280,00 e R$ 700,00 : aumento de 15%
    salários entre R$ 700,00 e R$ 1500,00 : aumento de 10%
    salários de R$ 1500,00 em diante : aumento de 5% Após o aumento ser realizado, informe na tela:
    o salário antes do reajuste;
    o percentual de aumento aplicado;
    o valor do aumento;
    o novo salário, após o aumento.
"""
salario_atual = float(input("Digite seu salário atual: "))

if salario_atual <= 280 and salario_atual > 0:
    novo_salario = salario_atual + (salario_atual*20)/100
    print(f"Seu salário atual é R${salario_atual}, ele terá um reajuste de 20% ({(salario_atual*20)/100}) e seu novo salário passará a ser R${novo_salario}")
elif salario_atual > 280 and salario_atual <= 700:
    novo_salario = salario_atual + (salario_atual*15)/100
    print(f"Seu salário atual é R${salario_atual}, ele terá um reajuste de 15% ({(salario_atual*15)/100}) e seu novo salário passará a ser R${novo_salario}")
elif salario_atual > 700 and salario_atual <= 1500:
    novo_salario = salario_atual + (salario_atual*10)/100
    print(f"Seu salário atual é R${salario_atual}, ele terá um reajuste de 10% ({(salario_atual*10)/100}) e seu novo salário passará a ser R${novo_salario}")
elif salario_atual > 1500:
    novo_salario = salario_atual + (salario_atual*5)/100
    print(f"Seu salário atual é R${salario_atual}, ele terá um reajuste de 05% ({(salario_atual*5)/100}) e seu novo salário passará a ser R${novo_salario}")
else:
    print("Valor inválido")


"""Exercício 12 - Faça um programa para o cálculo de uma folha de pagamento, sabendo que os descontos são do Imposto de Renda, que depende do salário bruto (conforme tabela abaixo) e 3% para o Sindicato e que o FGTS corresponde a 11% do Salário Bruto, mas não é descontado (é a empresa que deposita). O Salário Líquido corresponde ao Salário Bruto menos os descontos. O programa deverá pedir ao usuário o valor da sua hora e a quantidade de horas trabalhadas no mês.

Desconto do IR: - Salário Bruto até 900 (inclusive) - isento - Salário Bruto até 1500 (inclusive) - desconto de 5% - Salário Bruto até 2500 (inclusive) - desconto de 10% - Salário Bruto acima de 2500 - desconto de 20%

Imprima na tela as informações, dispostas conforme o exemplo abaixo. No exemplo o valor da hora é 5 e a quantidade de hora é 220.

Salário Bruto: (5 * 220)        : R$ 1100,00
(-) IR (5%)                     : R$   55,00
(-) INSS ( 10%)                 : R$  110,00
FGTS (11%)                      : R$  121,00
Total de descontos              : R$  165,00
Salário Liquido                 : R$  935,00
"""

valor_hora = float(input("Qual o valor da sua hora? "))
hrs_trabalhadas = int(input("Quantas horas você trabalhou esse mês? "))

salario_bruto = valor_hora * hrs_trabalhadas

if salario_bruto <= 900:
    desconto =  (salario_bruto * 10)/100
    salario_liq = salario_bruto - desconto
    print(f"Salário Bruto: ({valor_hora} * {hrs_trabalhadas})        : R$ {salario_bruto}\n(-) IR (isento)                     : R$   0,00\n(-) INSS ( 10%)                 : R$  {desconto}\nFGTS (11%)                      : R$  {(salario_bruto*11)/100}\nTotal de descontos              : R$  {desconto}\nSalário Liquido                 : R$  {salario_liq}")
elif salario_bruto > 900 and salario_bruto <= 1500:
    desconto = (salario_bruto*5)/100 + (salario_bruto * 10)/100
    salario_liq = salario_bruto - desconto
    print(f"Salário Bruto: ({valor_hora} * {hrs_trabalhadas})        : R$ {salario_bruto}\n(-) IR (5%)                     : R$   {(salario_bruto*5)/100}\n(-) INSS ( 10%)                 : R$  {(salario_bruto*10)/100}\nFGTS (11%)                      : R$  {(salario_bruto*11)/100}\nTotal de descontos              : R$  {desconto}\nSalário Liquido                 : R$  {salario_liq}")
elif salario_bruto > 1500 and salario_bruto <= 2500:
    desconto =(salario_bruto * 10)/100
    salario_liq = salario_bruto - (2 * desconto)
    print(f"Salário Bruto: ({valor_hora} * {hrs_trabalhadas})        : R$ {salario_bruto}\n(-) IR (10%)                     : R$   {(salario_bruto*10)/100}\n(-) INSS ( 10%)                 : R$  {(salario_bruto*10)/100}\nFGTS (11%)                      : R$  {(salario_bruto*11)/100}\nTotal de descontos              : R$  {2*desconto}\nSalário Liquido                 : R$  {salario_liq}")
else:
    desconto = (salario_bruto*20)/100 + (salario_bruto * 10)/100
    salario_liq = salario_bruto - desconto
    print(f"Salário Bruto: ({valor_hora} * {hrs_trabalhadas})        : R$ {salario_bruto}\n(-) IR (20%)                     : R$   {(salario_bruto*10)/100}\n(-) INSS ( 10%)                 : R$  {(salario_bruto*10)/100}\nFGTS (11%)                      : R$  {(salario_bruto*11)/100}\nTotal de descontos              : R$  {desconto}\nSalário Liquido                 : R$  {salario_liq}")

"""Exercício 13 - Faça um programa que leia um número e exiba o dia correspondente da semana. (1-Domingo, 2- Segunda, etc.), se digitar outro valor deve aparecer valor inválido."""
dia = int(input("Digite o número do dia da semana: "))

if dia == 1:
    print("Domingo")
elif dia == 2:
    print("Segunda-Feira")
elif dia == 3:
    print("Terça-feira")
elif dia == 4:
    print("Quarta-feira")
elif dia == 5:
    print("Quinta-feira")
elif dia == 6:
    print("Sexta-feira")
elif dia == 7:
    print("Sabado")
else:
    print("Valor invalido")

"""Exercício 14 - Faça um programa que lê as duas notas parciais obtidas por um aluno numa disciplina ao longo de um semestre, e calcule a sua média. A atribuição de conceitos obedece à tabela abaixo:

Média de Aproveitamento  Conceito
Entre 9.0 e 10.0         A
Entre 7.5 e 9.0          B
Entre 6.0 e 7.5          C
Entre 4.0 e 6.0          D
Entre 4.0 e zero         E

O algoritmo deve mostrar na tela as notas, a média, o conceito correspondente e a mensagem “APROVADO” se o conceito for A, B ou C ou “REPROVADO” se o conceito for D ou E."""

nota1 =  float(input("Digite a primeira nota: "))
nota2 =  float(input("Digite a segunda nota: "))
media = (nota1 + nota2)/2

if media >= 9.0 and media <= 10:
    print(f"Suas notas foram {nota1} e {nota2}, a média é {media}, seu conceito é A e você está APROVADO (A)")
elif media >= 7.5 and media <9.0:
    print(f"Suas notas foram {nota1} e {nota2}, a média é {media}, seu conceito é B e você está APROVADO (A)")
elif media >= 6.0 and media < 7.5:
    print(f"Suas notas foram {nota1} e {nota2}, a média é {media}, seu conceito é C e você está APROVADO (A)")
elif media >= 4.0 and media < 6.0:
    print(f"Suas notas foram {nota1} e {nota2}, a média é {media}, seu conceito é D e você está REPROVADO (A)")
elif media >= 0 and media < 4.0:
    print(f"Suas notas foram {nota1} e {nota2}, a média é {media}, seu conceito é E e você está REPROVADO (A)")
else:
    print("Valor invalido")

"""Exercício 15 - Exercício 15
Faça um programa que peça os 3 lados de um triângulo. O programa deverá informar se os valores podem ser um triângulo. Indique, caso os lados formem um triângulo, se o mesmo é: equilátero, isósceles ou escaleno.

Dicas:

Três lados formam um triângulo quando a soma de quaisquer dois lados for maior que o terceiro;
Triângulo Equilátero: três lados iguais;
Triângulo Isósceles: quaisquer dois lados iguais;
Triângulo Escaleno: três lados diferentes;"""

lado_1 = int(input("Digite o valor do primeiro lado: "))
lado_2 = int(input("Digite o valor do segundo lado: "))
lado_3 = int(input("Digite o valor do terceiro lado: "))
