#Exercício 3
taxa=0.5
custo=0
def soma_imposto():
    custo=float(input('Digite o valor do produto: '))
    return('O valor final com imposto é: ',custo + (custo * taxa))
print(soma_imposto())