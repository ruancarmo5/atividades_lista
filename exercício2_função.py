#Exercício 2
l = []
def maior_numero():
    for i in range(num):
        quant = int(input("Quanto números quer adicionar: "))
        for i in range(quant):
            numeros = float(input("Coloque um número: "))
            l.append(numeros)
    return('O maior número é',max(l))
print(maior_numero())