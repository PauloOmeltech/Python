#CABEÇALHO
print("="*15)
print("MÉDIA DE IDADES")
print("="*15)
#Criando contador
contador = 1
#Criando variável para acumular idades
soma = 0
#Contando até 5 pessoas
while contador <= 5:
#recebe a idade da pessoa
  idade = int(input(f"Digite a idade da {contador}ª pessoa: "))
#Acumula as idades
  soma = soma + idade
#Adiciona mais um ao contador
  contador = contador + 1
#Calcula a média e converte em inteiro
media = soma/5
media = int(media)
#Saída
print(f"A média das idades é: {media}")
