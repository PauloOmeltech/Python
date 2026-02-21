#cabeçalho
print("="*28)
print("CÁLCULO DE MÉDIA DOS ALUNOS.")
print("="*28)
#entradas
nota1 = float(input("Digite a nota do primeiro bimestre: \n"))
nota2 = float(input("Digite a nota do segundo bimestre: \n"))
nota3 = float(input("Digite a nota do terceiro bimestre: \n"))
nota4 = float(input("Digite a nota do quarto bimestre: \n"))
#processamento e saída
media = float(nota1+nota2+nota3+nota4)/4
if media>=9:
  print(f"Aprovado com média {media:.2f} e conceito A")
elif media>=7:
  print(f"Aprovado com média {media:.2f} e conceito B")
elif media>=6:
  print(f"Aprovado com média {media:.2f} e conceito C")
elif media>=5:
  print(f"Aprovado com média {media:.2f} e conceito D")
else:
  print(f"Reprovado com média {media:.2f} e conceito E")
print("Fim do programa.")
