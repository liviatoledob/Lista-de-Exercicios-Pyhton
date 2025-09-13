#exercicio 1
cidades = ["Okinawa", "Toquio", "Osaka", "Kyoto", "Yokohama"]

for cidade in cidades:
    print(f"Cidades Japonesas: {cidade}")
    
print()

#exercicio 3

notas = [5.5, 6.0, 7.0, 8.0, 8.0, 9.0]
aprovados = 0

for nota in notas:
    if nota >= 7:
        aprovados += 1 
        
print(f"O total de notas aprovadas é de: {aprovados}")

print()

#exercicio 5

lista_palavras = ["Que", "a", "força", "esteja", "com", "você"]

for palavra in lista_palavras:
    print(f"O comprimento da palavra {palavra} é de {len(palavra)} caracteres.")

python()
    
# exercicio 7

numeros_multiplos = [2, 6, 12, 15, 16, 21, 32]

for numero in numeros_multiplos:
    if numero % 3 == 0:
        print (f"Multiplos de 3 {numero} ")
    
print()

#exercicio 9
numeros_lista = [10, 29, 38, 47, 56, 100, 92, 83, 74, 65]

menor_numero = numeros_lista [0]

for numero in numeros_lista:
    if numero < menor_numero:
        menor_numero = numero
    
print(f"O menor numero da lista é: {menor_numero}")

print()

#exercicio 11
numeros_inteiros = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
soma_negativos = 0 

for inteiros in numeros_inteiros:
     if inteiros < 0:
         soma_negativos = soma_negativos + inteiros
    
print(f"A soma dos numeros negativos fica: {soma_negativos}")

print()

#exercicio 13

strings_de_numeros = ["5", "10", "15", "20", "25"]

inteiros_convertidos = []

for numero_string in strings_de_numeros:

  numero_int = int(numero_string)

  inteiros_convertidos.append(numero_int)

print(f"Lista de strings: {strings_de_numeros}")
print(f"Lista de inteiros: {inteiros_convertidos}")

print()

#exercicio 15

nomes_pessoas = ["Pedro", "Maria", "Livia", "Marian", "Analice", "Ana", "Giovanna", "Agata", "Maria Eduarda", "Maria Regina"]
indice = 0 

while indice < len(nomes_pessoas):
    nome_atual = nomes_pessoas[indice]
    print(nome_atual)
    if nome_atual == "Ana":
        break
    indice += 1
    
print()

#pt 2 exercicio 17

palavras_normais = ["abelha", "borboleta", "coelho", "dinossauro", "elefante"]

palavras_invertidas = []

for palavra in palavras_normais:

  palavras_invertidas.append(palavra[::-1])

print(palavras_invertidas)

print()

#exercicio 19

lista_numeros = [6, 12, 18, 24, 30, 36, 42, 48, 54, 60]

soma_pares = 0
contador_pares = 0

for numero in lista_numeros:
    if numero % 2 == 0: 
        soma_pares += numero
        contador_pares += 1

if contador_pares > 0: 
    media_pares = soma_pares / contador_pares
    print(f"A lista de números é: {lista_numeros}")
    print(f"A média dos números pares é: {media_pares}")
else:
    print("Não há números pares na lista.")
    
print()

#exercicio 21

nomes_robotica = ["Carlos", "Kevin", "Kaue", "Madu", "Vinicius"]

nomes_cinco_letras = []

for nome in nomes_robotica:
    if len(nome) > 5:
        nomes_cinco_letras.append(nome)

print(nomes_cinco_letras)

print()

#exercicio 23

numeros_pt1 = [7, 14, 21, 28, 35]
numeros_pt2 = [8, 16, 24, 32, 40]

for numero_1 in numeros_pt1:
    for numero_2 in numeros_pt2:
        produto = numero_1 * numero_2
        print(f"{numero_1} * {numero_2} = {produto}")
        
print()

#exercicio 25

lista_10numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for num in lista_10numeros:
    print(f"- Tabuada do {num} -")

    for i in range(1, 11):
        resultado = num * i
        print(f"{num} x {i} = {resultado}")
    print("\n")

print()

#exercicio 27

lista_numeros_mediana = [50, 45, 40, 35, 30, 25, 20, 15, 10, 5]

lista_numeros_mediana.sort()

for i in range(len(lista_numeros_mediana)):
    if i == (len(lista_numeros_mediana) // 2) - 1:
 
        valor1 = lista_numeros_mediana[i]
    if i == (len(lista_numeros_mediana) // 2):

        valor2 = lista_numeros_mediana[i]

mediana = (valor1 + valor2) / 2

print(f"Lista ordenada: {lista_numeros_mediana}")
print(f"O primeiro valor do meio é: {valor1}")
print(f"O segundo valor do meio é: {valor2}")
print(f"A mediana da lista é: {mediana}")

print()

# exercicio 29

matriz = [[11, 12, 13], [14, 15, 16]]

for linha in matriz:
    for elemento in linha:
        print(elemento, end=" ")

print()

#pt 3 exercicio 31
cidades_estados = {
    "Uberlândia": "Minas Gerais", 
    "Petrópolis": "Rio de Janeiro", 
    "Sobral": "Ceará"
}

for cidade, estado in cidades_estados.items():
    print(f"{cidade} está localizada no estado de {estado}")

print()

#exercicio 33

carro_suki = {
    "marca": "Honda",
    "modelo": "S2000",
    "ano": 2003,
    "preço": 15000000
}

print("Valores do carro:")
for valor in carro_suki.values():
    print(valor)

print()

#exercicio 35

idosinhos_perfil = {
    "Ivone" : 61,
    "Jurema" : 72,
    "Waldir" : 76,
    "Jacinto" : 80,
    "Vicentina" : 65
}

for nome,idade in idosinhos_perfil.items():
    print(f"O idoso {nome} tem {idade} anos")

print()

#exercicio 37

linguagens_dos_cursos = {
    "Análise e Desenvolvimento de Sistemas" : "JavaScript",
    "Ciência da Computação" : "SQL",
    "Ciência de Dados" : "Python",
    "Engenharia de Software": "Python",
    "Engenharia de Computação": "C++",
}

linguagem_procurada = "Python"
encontrado = False

for linguagem in linguagens_dos_cursos.values():
    if linguagem == linguagem_procurada:
        encontrado = True
        break 
    
if encontrado:
    print(f"A linguagem '{linguagem_procurada}' foi encontrada nos valores do dicionário.")
else:
    print(f"A linguagem '{linguagem_procurada}' não foi encontrada nos valores do dicionário.")

print()

#exercicio 39

paises_capitais = {
    "Brasil" : "Brasília",
    "China": "Pequim",
    "Coreia do Sul" : "Seul",
    "Japão": "Tóquio",
    "Tailândia": "Bangkok"
}

for pais, capital in paises_capitais.items():
    if pais == "Brasil":
        print(f"A capital do Brasil é: {capital}")
        break 

print()

#exercicio 41

famosos_2025 = {
    "Bruna Tavares" : 39,
    "Demi Moore": 62,
    "Sabrina Carpenter" : 26,
    "Scarlett Johansson": 40,
    "Taylor Swift" : 35
}

nomes_mais_30 = []

for nome, idade in famosos_2025.items():

    if idade > 30:

        nomes_mais_30.append(nome)

print(f"Dicionário de pessoas famosas: {famosos_2025}")
print(f"Nomes de pessoas com mais de 30 anos: {nomes_mais_30}")

print()

#exercicio 43

frase_miranha = "Com grandes poderes, vem grandes responsabilidades."

frequencia = {}

for letra in frase_miranha:
    if letra != " ":  
        if letra in frequencia:
            frequencia[letra] += 1
        else:
            frequencia[letra] = 1

frequencia_ordenada = dict(sorted(frequencia.items()))

print(frequencia_ordenada)

print()

#exercicio 45

estoque_cacau_show = {
    "Drageados Clássicos ao Leite com Licor 150g" : 101,
    "Marshmallow MonteBello Mousse de Chocolate 90g" : 32,
    "Tablete LaNut ao Leite e Branco Pistache 130g": 9,
    "Trufa La Creme ao Leite 13,5g": 6,
    "Wafer Biscoiteria Coberto ao Leite 80g" : 10,
}

for produto, quantidade in estoque_cacau_show.items():
    print(f"{produto}: {quantidade} unidades")
    if quantidade < 10:
        print("Estoque baixo!\n")
        
print()

#exercicio 47

quadrados_chave = {}

for numero in range(1, 11):
    quadrados_chave[numero] = numero ** 2

print(quadrados_chave)

print()

#exercicio 49

# Dicionário aninhado
paises_asia = {
    "China": {"capital": "Pequim", "população": 1_400_000_000},
    "Coreia do Sul": {"capital": "Seul", "população": 52_000_000},
    "Japão": {"capital": "Tóquio", "população": 125_800_000},
    "Índia": {"capital": "Nova Délhi", "população": 1_380_000_000},
    "Tailândia": {"capital": "Bangkok", "população": 69_800_000}
}

# Laços aninhados para mostrar as capitais
for pais, info in paises_asia.items():
    for chave, valor in info.items():
        if chave == "capital":
            print(f"A capital do país {pais} é {valor}.")
            
print()