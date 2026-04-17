""" 
CONCEITO 01 | TIPOS DE DADOS 

O tipo de informação que estamos trabalhando é importante para 
o computador saber o que é possível fazer com ela, por exemplo, em uma operação de soma
não seria possível somar um número a um texto.

Python é uma linguagem de tipagem dinÂmica, isso significa que não é necessário declarar 
o tipo de dado que será armazenado, ele reconhece automaticamente dependendo do valor atribuído.

Exemplos:
"""

print(11 + 10) # Números inteiros são do tipo int
print(1.5 + 1 + 0.5) # Números decimais são do tipo float
print(True) # Booleanos, só podem retornar verdadeiro (True) ou falso (False)
print(False)
print("Paulo") # Textos são do tipo String (str)

int()
float()
bool()
str()

""" 
CONCEITO 02 | VARIÁVEIS

É um espaço reservado na memória do computador para armazenar valores
em Pyhton tem a sintaxe nome = valor 

Exemplos:
"""
idade = 25 #Variável idade recebe o valor 25 e o Python já reconhece como sendo do tipo int (número inteiro)
print(idade)
altura = 1.73 #Variável altura recebe o valor 1.73 e o Python já reconhece como sendo do tipo float (número decimal)
print(altura)

internet_connected = True
print(internet_connected)

""" 
Acima a variável internet_connected recebe o valor True. Python já reconhece como sendo do tipo bool (booleana).
Aqui também observamos uma das boas práticas para atribuir nomes às variáveis, usar letras minúsculas e underline (snake case)
para nomes compostos, também é importante usar nomes que deixam claro para que serve aquela variável.

"""
nome = ("Jaci") #Variável nome recebe o valor "Paulo" e o Python já reconhece como sendo do tipo str (string)
print(nome)
""" 
CONSTANTES
As variáveis com valores fixos, que não se alteram durante toda a execução do programa são chamadas de constantes e 
são escritas com letras maiúsculas para indicar que seu valor não deve ser alterado. (convenção do Python).

Exemplo:
"""
NOME = ("Jaci e Paulo") #String (str)
ANO_DE_NASCIMENTO = 1983 #Número inteiro (int)
PI = 3.14 #Número decimal (float)
GRAMA_VERDE = True #Booleano (bool)

print(NOME)
print(ANO_DE_NASCIMENTO)
print(PI)
print(GRAMA_VERDE)

"""
OPERADORES ARITMÉTICOS
Usados para fazer cálculos matemáticos.
EXPONENCIAÇÃO **
MULTIPLICAÇÃO *
DIVISÃO /
DIVISÃO INTEIRA //
MÓDULO Retorna o resto de uma divisão inteira %
SOMA +
SUBTRAÇÃO -

Ordem de Precedência (PEMDAS)
Parênteses ()
Expoentes **
Multiplicação * e Divisão / (esquerda para a direita)
Adição + e Subtração - (esquerda para a direita) 

"""
produto_1 = 20
produto_2 = 10

print(produto_1 + produto_2)
print(produto_1 - produto_2)
print(produto_1 / produto_2)
print(produto_1 // produto_2)
print(produto_1 * produto_2)
print(produto_1 % produto_2)
print(produto_1 ** produto_2)

x = (10 + 5) * 4
y = (10 / 2) + 25 * ((2 - 2) ** 2)
print(x)
print(y)

"""
OPERADORES DE COMPARAÇÃO
Usados para comparar dois ou mais valores

IGUAL ==
DIFERENTE !=
MAIOR >
MENOR < 
MAIOR OU IGUAL >=
MENOR OU IGUAL <=

"""
saldo = 200
saque = 200

print(saldo == saque)
print(saldo != saque)
print(saldo > saque)
print(saldo >= saque)
print(saldo < saque)
print(saldo <= saque)

"""
OPERADORES DE ATRIBUIÇÃO
Atribui um valor a uma variável:

"""

saldo = 500
print(saldo)

saldo = 200
print(saldo)

saldo += 10
print(saldo)

saldo -= 5
print(saldo)

saldo //= 2
print(saldo)

saldo /= 2
print(saldo)

saldo *= 10
print(saldo)

saldo %= 4
print(saldo)

saldo **= 2
print(saldo)

"""
OPERADORES LÓGICOS

AND: para ser True tudo tem que ser True
OR: para ser True apenas um tem que ser True
NOT: Negação - inverte um valor True se torna False

Precedência Lógica:
Parênteses (): Sempre resolvidos primeiro.
NÃO (!, not,): Maior precedência entre operadores lógicos.
E (&&, and,): Executado antes do "OU".
OU (||, or,): Menor precedência, resolvido por último

"""
print(True and True and True)
print(True and False and True)
print(False and False and False)
print(True or True or True)
print(True or False or False)
print(False or False or False)

saldo = 1000
saque = 250
limite = 200
conta_especial = True

exp = saldo >= saque and saque <= limite or conta_especial and saldo >= saque
print(exp)

exp_2 = (saldo >= saque and saque <= limite) or (conta_especial and saldo >= saque)
print(exp_2)

conta_normal_com_saldo_suficiente = saldo >= saque and saque <= limite
conta_especial_com_saldo_suficiente = conta_especial and saldo >= saque

exp_3 = conta_normal_com_saldo_suficiente or conta_especial_com_saldo_suficiente
print(exp_3)

"""
OPERADORES DE IDENTIDADE
Verificam se dois objetos ocupam a mesma posição de memória.

IS:   

IS NOT:

"""
saldo = 1000
limite = 1000

print(saldo is limite)
print(saldo is not limite)

"""
OPERADORES DE ASSOCIAÇÃO

IN:   

NOT IN:

"""

frutas = ["limao", "uva"]
curso = "Curso de python"

print("laranja" not in frutas)
print("limao" in frutas)
print("Python" in curso)

"""
ESTRUTURAS CONDICIONAIS - IF ELIF ELSE

"""
conta_normal = False
conta_universitaria = False
conta_especial = True

saldo = 2000
saque = 1500
cheque_especial = 450

if conta_normal:

    if saldo >= saque:
        print("Saque realizado com sucesso!")
    elif saque <= (saldo + cheque_especial):
        print("Saque realizado com uso do cheque especial!")
    else:
        print("Não foi possivel realizar o saque, saldo insuficiente!")

elif conta_universitaria:

    if saldo >= saque:
        print("Saque realizado com sucesso!")
    else:
        print("Saldo insuficiente!")

elif conta_especial:
    print("Conta especial selecionada!")

else:
    print("Sistema não reconheceu seu tipo de conta, entre em contato com o seu gerente.")

"""
ESTRUTURA DE REPETIÇÃO FOR


texto = input("Informe um texto: ")
VOGAIS = "AEIOU"


# Exemplo utilizando um iterável - PARA CADA LETRA NA VARIAVEL TEXTO, VAI CHECAR UMA A UMA E IMPRIMIR AS VOGAIS
for letra in texto:
    if letra.upper() in VOGAIS:
        print(letra, end="")
else:
    print()  # adiciona uma quebra de linha


# Exemplo utilizando a função built-in range - AQUI SEGUE UMA SEQUENCIA DO 0 AO 51, CONTANDO DE 5 EM 5
for numero in range(0, 51, 5): 
    print(numero, end=" ")
print()


WHILE

opcao = -1

while opcao != 0:
    opcao = int(input("[1] Sacar \n[2] Extrato \n[0] Sair \n: "))

    if opcao == 1:
        print("Sacando...")
    elif opcao == 2:
        print("Exibindo o extrato...")
else:
    print("Obrigado por usar nosso sistema bancário, até logo!")


BREAK E CONTINUE
O Break interrompe a repetição e o continue Pula para o bloco seguinte.

while True:
    numero = int(input("Informe um número: "))

    if numero == 10:
        break

    if numero % 2 == 0:
        continue

    print(numero)

"""

""" 
FORMATAÇÃO DE STRINGS

"""

nome = "pAuLoEJaCi"

print(nome.upper()) # Todas as letras em maiúsculas
print(nome.lower()) # Todas as letras em minúsculas
print(nome.title()) # Apenas a primeira letra maiúscula

texto = "  Olá mundo!    "

print(texto + ".") # Adiciona o ponto final após os espaços na string acima 
print(texto.strip() + ".") # Retira todos os espaços dos dois lados
print(texto.rstrip() + ".") # Retira espaços à direita
print(texto.lstrip() + ".") # Retira espaços à esquerda

menu = "Python"

print("####" + menu + "####") # Concatenação de strings vom variáveis
print(menu.center(14)) # Centraliza a string da variável totalizando 14 caracteres
print(menu.center(14, "#")) # Centraliza a string da variável totalizando 14 caracteres e escolhe o símbolo para completar os espaços em branco
print("-".join(menu)) # Imprime a variável com cada letra intercalada com o símbolo entre as aspas Ex: lingua do P

"""
PROGRAMA QUE TRANSFORMA UM TEXTO NA 'LÍNGUA DO P'

A 'LÍNGUA DO P' É UMA BRINCADEIRA INFANTIL QUE CONSISTE EM COLOCAR UMA LETRA P APÓS CADA LETRA DE UMA PALAVRA.
EXEMPLO: PAULO E JACI --> Ficaria assim: 

PpApUpLpOp pEp pJpApCpI

Crie um programa que solicite uma entrada ao usuário e apresente esta entrada na língua do P.

"""
titulo = "TRADUTOR 'LÍNGUA DO P'"
print()
print(titulo.center(30, "#"))
print()
palavra = str(input(f"Digite uma palavra ou texto para traduzir, ou digite na língua do P para decodificar: "))
print("p".join(palavra))

"""
FORMATAÇÃO E CONCATENAÇÃO DE STRINGS - 02

"""
nome = "Paulo da Silva"
idade = 42
profissao = "Programador"
linguagem = "Python"
saldo = 45.435

dados = {"nome": "Guilherme", "idade": 28} # Dicionário com os dados

print("Nome: %s Idade: %d" % (nome, idade)) # Formato Python 2 - atualmente pouco usado.

"""
No exemplo acima o símbolo %s significa string e %d é o número inteiro, %f é usado para float. 
As variáveis são chamadas na parte final entre parênteses e devem ser colocadas na ordem correta que irão aparecer no texto.

"""

print("Nome: {} Idade: {}".format(nome, idade)) # O método format substitui o uso de %, aqui passado na ordem exata do texto.

print("Nome: {1} Idade: {0}".format(idade, nome)) 
print("Nome: {1} Idade: {0} Nome: {1} {1}".format(idade, nome))

"""
No exemplo acima atribui-se um número como índice de acordo com o mesmo índice da variável
"""

print("Nome: {nome} Idade: {idade}".format(nome=nome, idade=idade))
print("Nome: {name} Idade: {age} {name} {name} {age}".format(age=idade, name=nome))
print("Nome: {nome} Idade: {idade}".format(**dados))

"""
Nos exemplos acima atribui-se um nome como índice e pode ser chamado repetidas vezes dentro da string.
Na terceira linha faz a busca dos dados declarados no dicionário, no início do código.

"""

print(f"Nome: {nome} Idade: {idade}")
print(f"Nome: {nome} Idade: {idade} Saldo: {saldo:.2f}") # formatação de quantidade de números decimais após o ponto.
print(f"Nome: {nome} Idade: {idade} Saldo: {saldo:10.1f}") # O número 10 representa a quantidade de espaços em branco.

"""
O exemplo acima é chamado fstring 

Coloca-se a letra f no início indicando que a string será formatada e as variáveis são passadas entre chaves. 
Forma atualmente mais usada.
Também é possível chamar a variável várias vezes dentro do texto. 

"""

"""
FATIAMENTO DE STRINGS - É o processo de separar um texto ou iterável em fatias, escolhendo qual parte deseja imprimir ou usar no código.
Exemplo:

"""

nome = "Antonio Carlos da Silva e Rosangela Dos Santos Rocha"

print(nome[0]) # imprime somente a primeira letra (índice 0)
print(nome[-3]) # imprime de trás para frente a terceira letra
print(nome[:9]) # do ínicio 0 até o 9º índice
print(nome[10:]) # A partir do décimo índice até o final
print(nome[10:16]) # do trecho 10 ao 16
print(nome[10:16:2]) # Índice 10 ao 16, pulando de 2 em 2
print(nome[:]) # Toda a string
print(nome[::-1]) # Texto de trás para frente

"""
A sintaxe de fatiamento em Python é: [início:fim:passo]

10 = início (índice 10)

16 = fim (índice 16, não incluído)

2 = passo (pula de 2 em 2 caracteres)

"""

"""
LISTAS 

Podemos criar uma lista declarando os valores entre colchetes []
Exemplo 01: 

"""
frutas = ["laranja", "maca", "uva"]
print(frutas)
print(frutas[0])  # acesso direto a um item passando seu índice: 0 = laranja
print(frutas[2])  # uva
print(frutas[-1])  # Índices negativos percorrem a lista de trás para frente: uva
print(frutas[-3]) # Laranja

frutas = [] # Criação de uma lista vazia, pode-se adicionar itens.
print(frutas)

letras = list("python") # Através da classe list, neste caso a string python se transforma em uma lista
print(letras)

numeros = list(range(10)) # Criação com range, aqui cria uma lista do 0 ao 9
print(numeros)

carro = ["Ferrari", "F8", 420.000, 2020, 2900, "São Paulo", True] # Pode-se usar diferentes tipos de dados
print(carro)

"""
FATIAMENTO

Busca valores ou trechos específicos dentro de uma lista:
"""

lista = ["p", "y", "t", "h", "o", "n"]

print(lista[2:])  # ["t", "h", "o", "n"] -> Começa no índice 2 e vai até o final.
print(lista[:2])  # ["p", "y"] -> Começa no 0 e vai até o índice 2 - não incluído.
print(lista[1:3])  # ["y", "t"] -> do 1 ao 3
print(lista[0:3:2])  # ["p", "t"] -> do 0 ao 3 pulando de 2 em 2
print(lista[::])  # ["p", "y", "t", "h", "o", "n"] -> Lista inteira
print(lista[::-1])  # ["n", "o", "h", "t", "y", "p"] -> Lista invertida "espelhamento"

"""
MATRIZES: CRIAS UMA LISTA COM COLUNAS E LINHAS
NO EXEMPLO ABAIXO TEMOS:
PRIMEIRA LINHA: 1, a , 2
SEGUNDA LINHA: b, 3, 4
TERCEIRA LINHA: 6, 5, c

AS COLUNAS SÃO OS ITENS NA VERTICAL, DESTA FORMA:
PRIMEIRA COLUNA: 1, b, 6
SEGUNDA COLUNA: a, 3, 5
TERCEIRA COLUNA: 2, 4, c 
"""
matriz = [
    [1, "a", 2], 
    ["b", 3, 4],
    [6, 5, "c"]
]

print(matriz[0])  # [1, "a", 2] -> Imprime a primeira linha "base 0"
print(matriz[0][0])  # 1 Aqui são passadas duas coordenadas, indicando coluna e linha, neste exemplo o item 0 - 0 é o número 1, primeiro da lista.
print(matriz[0][-1])  # 2 Linha 0 buscando de trás para frente.
print(matriz[-1][-1])  # "c" inverte a matriz e busca iniciando no último item

"""
ITERAÇÃO DE LISTAS

Pode-se usar o for para percorrer os itens de uma lista de seguinte forma:

"""

carros = ["gol", "celta", "palio"]

for cadacarro in carros:
    print(cadacarro)


for indice, cadacarro in enumerate(carros): # A função enumerate imprime o índice e o item juntos.
    print(f"{indice}: {cadacarro}")

# Filtrar lista
numeros = [1, 30, 21, 2, 9, 65, 34]
pares = [cadanumero for cadanumero in numeros if cadanumero % 2 == 0] # Filtra somente os pares
print(pares)

# Modificar valores
numeros = [1, 30, 21, 2, 9, 65, 34]
quadrado = [cadanumero**2 for cadanumero in numeros] # Coloca todos números ao quadrado
print(quadrado)

"""
MÉTODOS DE LISTAS:

append - Adiciona novos itens à lista.

"""
lista = []

lista.append(1)
lista.append("Python")
lista.append([40, 30, 20])

print(lista)  # [1, "Python", [40, 30, 20]]

# clear - Limpa a lista

lista = [1, "Python", [40, 30, 20]]

print(lista)  # [1, "Python", [40, 30, 20]]

lista.clear()

print(lista)  # []

"""
copy - cria uma cópia da lista e mantém a original, as alterações feitas na cópia não afetam a lista original.

"""
lista = [1, "Python", [40, 30, 20]]

l2 = lista.copy() # Os valores armazenados em l2 serão uma cópia da lista original que podem ser alterados. 

print(lista)  # [1, "Python", [40, 30, 20]]

# Método count - faz a contagem de quantas vezes um item se repete na lista

cores = ["vermelho", "azul", "verde", "azul"]

print(cores.count("vermelho"))  # aparece 1 vez
print(cores.count("azul"))  # aparece 2 vezes
print(cores.count("verde"))  # apenas 1

# Método extend - unifica uma lista a outra, o comando append adiciona item por item, o extend permite unir uma lista inteira a outra.

linguagens = ["python", "js", "c"]

print(linguagens)  # ["python", "js", "c"]

linguagens.extend(["java", "csharp"]) # Aqui acrescenta-se uma lista a outra já existente

print(linguagens)  # ["python", "js", "c", "java", "csharp"]

# Método index - Mostra qual o a primeira ocorrência de um item

linguagens = ["python", "js", "c", "java", "csharp"]

print(linguagens.index("java"))  # 3 -> a primeira ocorrência do item java está no índice 3
print(linguagens.index("python"))  # 0

# Método pop - Retira itens da lista, de trás para frente. Método "Pilha de pratos - o último inserido é o primeiro a sair"

linguagens = ["python", "js", "c", "java", "csharp"] # csharp foi o último elemento adicionado.

print(linguagens.pop())  # csharp > O primeiro comando vai retirar o último item que foi adicionado. 
print(linguagens.pop())  # java > retirado csharp, o item java passa a ser o último, retirado agora.
print(linguagens.pop())  # c
print(linguagens.pop(0))  # python > neste caso o parâmetro 0 indica qual item queremos retirar.
print(linguagens.pop(1))  # js > neste caso o parâmetro 1 indica qual item queremos retirar.

# Método remove - retira itens de uma lista, neste caso não se passa o índice, e sim o próprio item que deseja retirar.

linguagens = ["python", "js", "c", "java", "csharp", "c"]

linguagens.remove("c") # Passa o nome do item que deseja retirar. Retira somente a primeira ocorrência, itens repetidos são mantidos.

print(linguagens)  # ["python", "js", "java", "csharp", "c"]

# Método reverse - imprime a lista de trás para frente

linguagens = ["python", "js", "c", "java", "csharp"]

linguagens.reverse()

print(linguagens)  # ["csharp", "java", "c", "js", "python"]


# Método sort - Coloca em ordem alfabética ou tamanho da string 'lambda'

linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.sort()  # ["c", "csharp", "java", "js", "python"] - ordem alfabética de A para Z
print(linguagens)

# O
linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.sort(reverse=True)  # ["python", "js", "java", "csharp", "c"] - ordem alfabética de Z para A - Argumento (reverse=True)
print(linguagens)

linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.sort(key=lambda x: len(x))  # ["c", "js", "java", "python", "csharp"] -> Do menor para o maior

"""
Acima a função lambda x: percorre cada item da lista e o argumento len(x) pega o tamanho de cada.

"""
print(linguagens)

linguagens = ["python", "js", "c", "java", "csharp"]
linguagens.sort(key=lambda x: len(x), reverse=True)  # ["python", "csharp", "java", "js", "c"] -> Do maior para o menor
print(linguagens)

"""
TUPLAS : SÃO PARECIDAS COM AS LISTAS, MAS NÃO PODEM TER SEUS VALORES ALTERADOS.

São declaradas entre parênteses e separadas por vírgulas, uma boa prática para identificar tuplas é colocar uma vírgula no final 
após o último item.

"""
# Exemplo 1: Declaração com parênteses:

frutas = (
    "laranja",
    "pera",
    "uva",
)
print(frutas)

# Exemplo 2: Declaração com a função tuple
letras = tuple("python") # Aqui a palavra python ficaria ("p", "y", "t", "h", "o", "n",), converte a string em tupla, tornando-a imutável.
print(letras)

numeros = tuple([1, 2, 3, 4]) # Converte a lista em tupla tornando-a imutável
print(numeros)

pais = ("Brasil",) # tupla de apenas um item
print(pais)

# Acesso direto - digitando o índice desejado
frutas = ("maçã", "laranja", "uva", "pera",)

print(frutas[0])  # maçã
print(frutas[2])  # uva
print(frutas[-1])  # pera
print(frutas[-3])  # laranja

# Matriz com tupla - cria uma tabela com valores fixos, não pode ser alterada.

matriz = (
    (1, "a", 2),
    ("b", 3, 4),
    (6, 5, "c"),
)

print(matriz[0])  # (1, "a", 2)
print(matriz[0][0])  # 1
print(matriz[0][-1])  # 2
print(matriz[-1][-1])  # "c"

# Fatiamento

tupla = ("p", "y", "t", "h", "o", "n",)

print(tupla[2:])  # ("t", "h", "o", "n")
print(tupla[:2])  # ("p", "y")
print(tupla[1:3])  # ("y", "t")
print(tupla[0:3:2])  # ("p", "t")
print(tupla[::])  # ("p", "y", "t", "h", "o", "n")
print(tupla[::-1])  # ("n", "o", "h", "t", "y", "p")

# Iteração for com tuplas

carros = (
    "gol",
    "celta",
    "palio",
)

for cadacarro in carros:
    print(cadacarro)


for indice, cadacarro in enumerate(carros):
    print(f"{indice}: {cadacarro}")

# Métodos - Com tupas temos apenas 3
# count - Faz a contagem de itens existentes na tupla
cores = (
    "vermelho",
    "azul",
    "verde",
    "azul",
)

print(cores.count("vermelho"))  # 1
print(cores.count("azul"))  # 2
print(cores.count("verde"))  # 1

# index - Mostra em qual índice está a primeira ocorrência do item desejado
linguagens = ("python", "js", "c", "java", "csharp",)

print(linguagens.index("java"))  # 3
print(linguagens.index("python"))  # 0

# len - Contagem total de itens da tupla
linguagens = (
    "python",
    "js",
    "c",
    "java",
    "csharp",
)

print(len(linguagens))  # 5

"""
DICIONÁRIOS 

Formados por pares chave:valor onde as chaves são únicas e imutáveis, já os valores podem ser alterados, são declarados entre colchetes {}
e cada chave:valor separados por vírgulas 

"""
pessoa = {"nome": "Paulo", "idade": 42} # A variável pessoa armazena um dicionário com a chave nome e valor Paulo e a chave idade com o valor 42. 
print(pessoa)

pessoa = dict(nome="Paulo", idade=42) # A classe dict transforma os dados dentro do parênteses em um dicionário.
print(pessoa)

pessoa["telefone"] = "3333-1234"  # {"nome": "Guilherme", "idade": 28, "telefone": "3333-1234"} - Adiciona mais um par de chave:valor ao dicionário. 
print(pessoa)

"""
ACESSANDO OS DADOS DO DICIONÁRIO

"""
dados = {"nome": "Paulo", "idade": 42, "telefone": "3333-1234"}

print(dados["nome"])  # "Paulo"
print(dados["idade"])  # 42
print(dados["telefone"])  # "3333-1234"

dados["nome"] = "Maria" # Substitui o valor para a chave nome
dados["idade"] = 18
dados["telefone"] = "9988-1781"

print(dados)  # {"nome": "Maria", "idade": 18, "telefone": "9988-1781"}

"""
Aninhando dicionários - No exemplo abaixo, criamos um dicionário chamado contatos com o endereço de e-mail como chave 
onde o valor de cada e-mail é um outro dicionário aninhado contendo o nome e telefone associado ao e-mail.

"""
contatos = {
    "paulo@gmail.com": {"nome": "Paulo", "telefone": "3333-2221", "empresa": "IJC"},
    "giovanna@gmail.com": {"nome": "Giovanna", "telefone": "3443-2121"},
    "chappie@gmail.com": {"nome": "Chappie", "telefone": "3344-9871"},
    "melaine@gmail.com": {"nome": "Melaine", "telefone": "3333-7766"},
}

telefone = contatos["giovanna@gmail.com"]["telefone"]  # "3443-2121"  
print(telefone)

empresa = contatos["paulo@gmail.com"]["empresa"]
print(empresa)

try:
    empresa = contatos["chappie@gmail.com"]["empresa"] # Aqui este contato não tem nenhuma empresa associada a ele, gerando a mensagem de erro.
    print(empresa)
except KeyError:
    print("Valor não localizado para este contato!")

"""
Comando for com dicionários

"""
contatos = {
    "guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"},
    "giovanna@gmail.com": {"nome": "Giovanna", "telefone": "3443-2121"},
    "chappie@gmail.com": {"nome": "Chappie", "telefone": "3344-9871"},
    "melaine@gmail.com": {"nome": "Melaine", "telefone": "3333-7766"},
}

for cadaemailchave in contatos:
    print(cadaemailchave, contatos[cadaemailchave])

print("=" * 100)

for cadaemailchave, nometelefone in contatos.items():
    print(cadaemailchave, nometelefone)

"""
MÉTODOS PARA DICIONÁRIOS

"""

# clear - limpa todos os dados

contatos = {
    "guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"},
    "giovanna@gmail.com": {"nome": "Giovanna", "telefone": "3443-2121"},
    "chappie@gmail.com": {"nome": "Chappie", "telefone": "3344-9871"},
    "melaine@gmail.com": {"nome": "Melaine", "telefone": "3333-7766"},
}

contatos.clear()
print(contatos)  # {}

# copy - Cria uma cópia do dicionário que pode ser alterada, sem alteração do original.

contatos = {"guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"}}

copia = contatos.copy()
copia["guilherme@gmail.com"] = {"nome": "Gui"}

print(contatos["guilherme@gmail.com"])  # {"nome": "Guilherme", "telefone": "3333-2221"}

print(copia["guilherme@gmail.com"])  # {"nome": "Gui"}

# fromkeys - Cria novas chaves em um dicionário

resultado = dict.fromkeys(["nome", "telefone"])  # {"nome": None, "telefone": None} Cria a chave sem valor vinculado (none)
print(resultado)

resultado = dict.fromkeys(["nome", "telefone"], "vazio")  # {"nome": "vazio", "telefone": "vazio"} cria um valor padrão para as chaves
print(resultado)

# get - Para saber se a chave existe em um dicionário

contatos = {"guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"}}

# contatos["chave"]  # KeyError

resultado = contatos.get("chave")  # None pois esta chave não existe
print(resultado)

resultado = contatos.get("chave", {})  # {} os colchetes é o retorno quando a chave não é encontrada.
print(resultado)

resultado = contatos.get(
    "guilherme@gmail.com", {}
)  
print(resultado) # {"guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"}

# itens - retorna uma tupla com todos os elementos existentes no dicionário

contatos = {"guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"}}

resultado = contatos.items()  # dict_items([('guilherme@gmail.com', {'nome': 'Guilherme', 'telefone': '3333-2221'})])
print(resultado)

# keys - retorna somente as chaves em forma de tupla

contatos = {"guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"}}

resultado = contatos.keys()  # dict_keys(['guilherme@gmail.com'])
print(resultado)

# values - retorna somente os valores, omitindo as chaves em forma de tupla
contatos = {
    "guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"},
    "giovanna@gmail.com": {"nome": "Giovanna", "telefone": "3443-2121"},
    "chappie@gmail.com": {"nome": "Chappie", "telefone": "3344-9871"},
    "melaine@gmail.com": {"nome": "Melaine", "telefone": "3333-7766"},
}

resultado = (
    contatos.values()
)  # dict_values([{'nome': 'Guilherme', 'telefone': '3333-2221'}, {'nome': 'Giovanna', 'telefone': '3443-2121'}, {'nome': 'Chappie', 'telefone': '3344-9871'}, {'nome': 'Melaine', 'telefone': '3333-7766'}])  # noqa
print(resultado)

# pop - remover valores chave do dicionário
contatos = {"guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"}}

resultado = contatos.pop("guilherme@gmail.com")  # {'nome': 'Guilherme', 'telefone': '3333-2221'}
print(resultado)

resultado = contatos.pop("guilherme@gmail.com", {})  # {}
print(resultado)

# popitem() - remover valores chave do dicionário em sequência de entradas ou pode ser declarada nos parenteses qual chave deseja remover
contatos = {"guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"}}

resultado = contatos.popitem()  # ('guilherme@gmail.com', {'nome': 'Guilherme', 'telefone': '3333-2221'})
print(resultado)

contatos.popitem()  # KeyError # Quando os valores chave acabam dá erro

# setdefault - Verifica se a chave já existe, caso sim, não altera, caso a chave não exista cria uma nova e acrescenta ao dicionário.

contato = {"nome": "Guilherme", "telefone": "3333-2221"}

contato.setdefault("nome", "Giovanna")  # "Guilherme"
print(contato)  # {'nome': 'Guilherme', 'telefone': '3333-2221'} nesta parte o nome guilherme já existe e não foi alterado

contato.setdefault("idade", 28)  # 28
print(contato)  # {'nome': 'Guilherme', 'telefone': '3333-2221', 'idade': 28} aqui a idade ainda não existia e foi criada uma chave nova

# update - atualiza uma chave com um novo dicionário, modificando seus valores, cria novas chaves caso não existam
contatos = {"guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"}}

contatos.update({"guilherme@gmail.com": {"nome": "Gui"}})
print(contatos)  # {'guilherme@gmail.com': {'nome': 'Gui'}}

contatos.update({"giovanna@gmail.com": {"nome": "Giovanna", "telefone": "3322-8181"}})
# {'guilherme@gmail.com': {'nome': 'Gui'}, 'giovanna@gmail.com': {'nome': 'Giovanna', 'telefone': '3322-8181'}}
print(contatos)

# in - verifica se um valor existe em um dicionário

contatos = {
    "guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"},
    "giovanna@gmail.com": {"nome": "Giovanna", "telefone": "3443-2121"},
    "chappie@gmail.com": {"nome": "Chappie", "telefone": "3344-9871"},
    "melaine@gmail.com": {"nome": "Melaine", "telefone": "3333-7766"},
}

resultado = "guilherme@gmail.com" in contatos  # True
print(resultado)

resultado = "megui@gmail.com" in contatos  # False
print(resultado)

resultado = "idade" in contatos["guilherme@gmail.com"]  # False
print(resultado)

resultado = "telefone" in contatos["giovanna@gmail.com"]  # True
print(resultado)

# del - apaga itens do dicionario

contatos = {
    "guilherme@gmail.com": {"nome": "Guilherme", "telefone": "3333-2221"},
    "giovanna@gmail.com": {"nome": "Giovanna", "telefone": "3443-2121"},
    "chappie@gmail.com": {"nome": "Chappie", "telefone": "3344-9871"},
    "melaine@gmail.com": {"nome": "Melaine", "telefone": "3333-7766"},
}

del contatos["guilherme@gmail.com"]["telefone"] # deleta o valor telefone da chave guilherme@gmail
del contatos["chappie@gmail.com"] # deleta a chave e todos os valores

# {'guilherme@gmail.com': {'nome': 'Guilherme'}, 'giovanna@gmail.com': {'nome': 'Giovanna', 'telefone': '3443-2121'}, 'melaine@gmail.com': {'nome': 'Melaine', 'telefone': '3333-7766'}}  # noqa
print(contatos)

"""
CONJUNTOS - Conjuntos (sets) em Python são coleções desordenadas de elementos únicos e imutáveis, 
delimitados por chaves {} ou pela função set(). Eles removem duplicatas automaticamente, 
não suportam indexação (ordem não garantida) e são ideais para operações matemáticas como união, intersecção e diferença.

"""
numeros = set([1, 2, 3, 1, 3, 4]) # Declaração de um conjunto de números, abaixo o print elimina os itens duplicados
print(numeros)  # {1, 2, 3, 4}

letras = set("abacaxi")
print(letras)  # {"b", "a", "c", "x", "i"}

carros = set(("palio", "gol", "celta", "palio"))
print(carros)  # {"gol", "celta", "palio"}

# Acessando os dados
numeros = {1, 2, 3, 2}

numeros = list(numeros)

print(numeros[0])

# ITERAÇÃO - Também é possível percorrer os itens de um conjunto

carros = {"gol", "celta", "palio"}

for cadacarro in carros:
    print(carro)

for indice, cadacarro in enumerate(carros):
    print(f"{indice}: {cadacarro}")

# .union - permite unir dois conjuntos, formando um só, elimina as repetições

conjunto_a = {1, 2, 3}
conjunto_b = {3, 4, 1, 5}

resultado = conjunto_a.union(conjunto_b)
print(resultado) # Saída: {1, 2, 3, 4, 5}

# .intersection - retorna os elementos que estão presentes em AMBOS os conjuntos

conjunto_a = {1, 2, 3, 5}
conjunto_b = {2, 3, 4, 5}

resultado = conjunto_a.intersection(conjunto_b)
print(resultado) # Saída: {2, 3, 5}

# .difference - retorna um novo conjunto contendo os elementos que estão em conjunto_a mas NÃO estão em conjunto_b

conjunto_a = {1, 2, 3}
conjunto_b = {2, 3, 4}

resultado = conjunto_a.difference(conjunto_b)
print(resultado)

resultado = conjunto_b.difference(conjunto_a)
print(resultado)

# .symmetric_difference() retorna um novo conjunto contendo os elementos que estão em apenas um dos conjuntos (exclusividade mútua)
# Elementos que estão em A ou em B, mas não em ambos (união exclusiva - junta os dois conjuntos e exclui aqueles que aparecem em ambos)

conjunto_a = {1, 2, 3}
conjunto_b = {2, 3, 4}

resultado = conjunto_a.symmetric_difference(conjunto_b)
print(resultado)

"""
.issubset -> verificar se um conjunto (set) é um subconjunto de outro, ou seja, 
se todos os elementos do conjunto original estão contidos em um segundo conjunto.

Sintaxe: 
conjunto_a.issubset(conjunto_b)

conjunto_a: O conjunto que se deseja verificar (o possível subconjunto).
conjunto_b: O conjunto que é verificado (o conjunto principal).
Retorno: True se todos os elementos de a estiverem em b, caso contrário False.
"""
conjunto_a = {1, 2, 3}
conjunto_b = {4, 1, 2, 5, 6, 3}

resultado = conjunto_a.issubset(conjunto_b)  # True
print(resultado)

resultado = conjunto_b.issubset(conjunto_a)  # False
print(resultado)

"""
.issuperset - O método .issuperset() em Python é utilizado para verificar se um conjunto (set) 
contém todos os elementos de outro conjunto (seja ele um set, lista, tupla, etc.)

Em termos matemáticos, ele verifica se o conjunto A é um superconjunto do conjunto B

Sintaxe
conjunto_principal.issuperset(outro_conjunto)

conjunto_principal: O conjunto que se deseja verificar se é maior ou igual.
outro_conjunto: O conjunto (ou iterável) cujos elementos serão verificados.
Retorno: True (se for superconjunto) ou False (se não for).

EXEMPLO:

# Definindo os conjuntos
linguagens_python = {"Python", "C", "Java"}
linguagens_base = {"Python", "C"}

# Verifica se linguagens_python contém tudo que está em linguagens_base
print(linguagens_python.issuperset(linguagens_base))  # Saída: True

# Exemplo falso: base não é superconjunto de python
print(linguagens_base.issuperset(linguagens_python))  # Saída: False

Você pode usar o operador >= para obter o mesmo resultado.
print(linguagens_python >= linguagens_base)

"""
conjunto_a = {1, 2, 3}
conjunto_b = {4, 1, 2, 5, 6, 3}

resultado = conjunto_a.issuperset(conjunto_b)  # False pois o conjunto a não contem todos os elementos do conjunto b
print(resultado)

resultado = conjunto_b.issuperset(conjunto_a)  # True pois o conjunto b contém todos os elementos do conjunto a
print(resultado)

""" 
.isdisjoint -  em Python é utilizado para verificar se dois conjuntos (sets) são disjuntos, 
ou seja, se eles não possuem nenhum elemento em comum. 

Retorna True: Se a interseção entre os dois conjuntos for vazia (nenhum elemento igual).
Retorna False: Se houver pelo menos um elemento presente em ambos os conjuntos. 

Sintaxe
conjunto1.isdisjoint(conjunto2)

"""
conjunto_a = {1, 2, 3, 4, 5}
conjunto_b = {6, 7, 8, 9}
conjunto_c = {1, 0}

resultado = conjunto_a.isdisjoint(conjunto_b)  # True pois o conjunto a é totalmente diferente do conjunto b
print(resultado)

resultado = conjunto_a.isdisjoint(conjunto_c)  # False pois o conjunto a tem elementos em comum com o conjunto c
print(resultado)

# add - adiciona novos elementos ao conjunto

sorteio = {1, 23}
print(sorteio)

sorteio.add(25)  # {1, 23, 25}
print(sorteio)

sorteio.add(42)  # {1, 23, 25, 42}
print(sorteio)

sorteio.add(25)  # {1, 23, 25, 42} -> Não adiciona um elemento já existente
print(sorteio)

# clear - limpa o conjunto, apaga os elementos
sorteio = {1, 23}

print(sorteio)  # {1,23}

sorteio.clear()

print(sorteio)  # {}

# .copy - faz uma cópia do conjunto e mantém o original

sorteio = {1, 23}

print(sorteio)  # {1, 23}

b = sorteio.copy()
b.add(35) # Se alterar a cópia não altera o conjunto original

print(sorteio)  # {1, 23}
print(b)

"""
.discard - utilizado para remover um elemento específico de um conjunto (set). 
A sua principal característica, que o diferencia do método .remove(), é a segurança: 
se o elemento não existir no conjunto, o .discard() não levanta erro (não interrompe o programa), ele simplesmente não faz nada. 

"""
numeros = {1, 2, 3, 1, 2, 4, 5, 5, 6, 7, 8, 9, 0}

print(numeros)  # {1, 2, 3, 4, 5, 6, 7, 8, 9, 0}

numeros.discard(1)
numeros.discard(45) # não acontece erro

print(numeros)  # {2, 3, 4, 5, 6, 7, 8, 9, 0}

"""
.pop - O método .pop() em conjuntos (set) do Python é utilizado para remover e retornar um elemento arbitrário do conjunto. 
Diferente do .pop() em listas, que remove o último elemento, o método no conjunto remove um item de forma aleatória, 
já que conjuntos são coleções não ordenadas

"""
numeros = {1, 2, 3, 1, 2, 4, 5, 5, 6, 7, 8, 9, 0}

print(numeros)  # {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
print(numeros.pop())  # 0
print(numeros.pop())  # 1
print(numeros)  # {2, 3, 4, 5, 6, 7, 8, 9}

"""
.remove - utilizado para excluir um elemento específico de um conjunto existente. 
Ele modifica o conjunto original diretamente. Recebe como argumento o valor que você deseja remover. 
Se o elemento estiver presente, ele será removido.

Exemplo: 
frutas = {"maçã", "banana", "laranja"}
frutas.remove("banana")
print(frutas)
# Saída: {'maçã', 'laranja'} (a ordem pode variar)
"""
numeros = {1, 2, 3, 1, 2, 4, 5, 5, 6, 7, 8, 9, 0}

print(numeros)  # {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
print(numeros.remove(0))  # 0
print(numeros)  # {1, 2, 3, 4, 5, 6, 7, 8, 9}

# len -> mostra a quantidade de itens dentro do conjunto

numeros = {1, 2, 3, 1, 2, 4, 5, 5, 6, 7, 8, 9, 0}

print(len(numeros))  # 10

# in faz a checagem se um valor está contido em um conjunto

numeros = {1, 2, 3, 1, 2, 4, 5, 5, 6, 7, 8, 9, 0}

print(1 in numeros)  # True
print(10 in numeros)  # False

