from time import sleep

def contador(inicio, fim, passo):
    if passo > 0:
        fim += 1
    else:
        fim -= 1

    for c in range(inicio, fim, passo):
        print(c, end=' ')
        sleep(0.3)

    print('FIM')

print('Primeira Contagem!')
contador(1, 10, 1)
print('Segunda Contagem!')
contador(10, 0, -2)

print('=-'*15)

inicio = int(input('Inicio: '))
fim = int(input('Fim: '))
passo = int(input('Passo: '))

contador(inicio, fim, passo)