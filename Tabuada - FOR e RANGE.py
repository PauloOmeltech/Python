#Cabeçalho
print("="*23)
print("CALCULADORA DE TABUADAS")
print("="*23)
#Entrada de dados - criar variavel para pedir ao usuario digitar um número:
numero = int(input("Digite um número para calcular sua tabuada: \n"))
#Criando a estrutura de repetição
for i in range(1,11,1):
  print(f"{numero} X {i} = {numero*i}")
