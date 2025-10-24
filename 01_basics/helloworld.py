'print ("Hello World")'

#%%
# Soma simples
numero1 = int(input('Escolha um número: '))
numero2 = int(input('Escolha outro número: '))
print (numero1 + numero2)

#%%
# Calcular média de 3 notas de 0 a 10

nota1 = float(input('Olá aluno, tudo bem? por favor insira a primeira nota: '))
nota2 = float(input('muito bem! agora, a segunda nota: '))
nota3 = float(input('excelente! agora a próxima: '))
media = (nota1 + nota2 + nota3)/3
print (round(media,3))

# %%
# Par ou ímpar

number = int(input('Coloque um número: '))

if number % 2 == 1:
    number3 = 'Ímpar'
else:
    number3 = 'Par'

print('seu número é',number3)

# %%
# Área do retângulo

largura = int(input('bota a largura do seu tringulo aí, friend: ')) 
altura = int(input('bota a altura do seu triangulo aí, friend: ')) 

print (round((largura*altura)))

# %%
# Conversor de temperatura
# Fórmula: F = (C × 9/5) + 32

temp = int(input('Quantos graus C° está no momento? '))
firehint = (temp * (9/5) + 32)
print (firehint)


# %%
