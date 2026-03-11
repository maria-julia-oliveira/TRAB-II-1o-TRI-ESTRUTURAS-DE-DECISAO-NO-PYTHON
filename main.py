# #01
# num1 = input("Digite o primeiro número: ")
# num2 = input("Digite o segundo número: ")
# if num1 > num2:
#   print("O primeiro número é maior.")  
# else:
#   print("O segundo número é maior.")

# #02
# valor = int(input("Digite um valor: "))
# if valor > 0:
#   print("O valor é positivo.")
# else:
#   print("O valor é negativo.")
  
# #03
# letra = input("Digite seu sexo: ")
# if letra == "M":
#   print("Masculino")
# elif letra == "F":
#   print("Feminino")
# else:
#   print("Sexo inválido")
# #04
# vogal = input("Digite uma letra: ")
# if vogal == "a" or vogal == "e" or vogal == "i" or vogal == "o" or vogal == "u":
#    print("É uma vogal")
# else:
#    print("É uma consoante")
# #05
# nota1 = float(input("Digite a primeira nota: "))
# nota2 = float(input("Digite a segunda nota: "))
# media = (nota1 + nota2) / 2
# if media >= 7:
#   print("Aprovado")
# elif media == 10:
#   print("Aprovado com Distinção")
# else:
#   print("Reprovado")
# #06
# produto1 = float(input("Digite o preço do primeiro produto: "))
# produto2 = float(input("Digite o preço do segundo produto: "))
# produto3 = float(input("Digite o preço do terceiro produto: "))
# if produto1 < produto2 and produto1 < produto3:
#    print("Você deve comprar o primeiro produto.")
# elif produto2 < produto1 and produto2 < produto3:
#    print("Você deve comprar o segundo produto.")
# else:
#    print("Você deve comprar o terceiro produto.")
# #07
# turno = input("Digite o turno em que você estuda (M-matutino ou V-Vespertino ou N- Noturno): ")
# if turno == "M":
#    print("Bom Dia!")
# elif turno == "V":
#    print("Boa Tarde!")
# elif turno == "N":
#    print("Boa Noite!")
# else:
#    print("Valor Inválido!")
# #08
# salario =  float(input("Digite o valor do seu salário: "))
# aumento = 0
# if salario < 280:
#   aumento = salario * 0.20
#   print("O aumento foi de 20%")
# elif salario >= 280 and salario < 700:
#   aumento = salario * 0.15
#   print("O aumento foi de 15%")
# elif  salario >= 700 and salario < 1500:
#   aumento = salario * 0.10
#   print("O aumento foi de 10%")
# else:
#   aumento = salario * 0.05
# print("O aumento foi de 5%")
# print("O salário antes do reajuste: R$", salario)
# print("O valor do aumento: R$ ", aumento )
# print("O novo salário, após o aumento: R$ ", salario + aumento)
#09
dia = int(input("Digite o número do dia da semana (1 a 7):"))
if dia == 1:
  print("Domingo")
elif dia == 2:
  print("Segunda-Feira")
elif dia == 3:
  print("Terça-Feira")
elif dia == 4:
  print("Quarta-Feira")
elif dia == 5:
  print("Quinta-Feira")
elif dia == 6:
  print("Sexta-Feira")
elif dia == 7:
  print("Sábado")
else:
  print("Valor inválido!")
#10
nota3 = float(input("Digite a primeira nota: "))
nota4 = float(input("Digite a segunda nota: "))
media1 = (nota1 + nota2) / 2
if media1 >= 9 and media1<= 10:
  print("A")
elif media1 >= 7.5 and media1 <= 9:
  print("B")
elif media1 >= 6 and media1 <= 7.5:
  print("C")
elif media1 >= 4 and media1 <= 6:
  print("D")
elif media1 >= 4 and media1 <= 0:
  print("E")
if 