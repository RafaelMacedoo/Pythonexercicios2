time = list()
jogador = dict()
gols = list()

while True:
    print('=-' * 30)
    jogador.clear()
    jogador['Nome'] = str(input('Nome do jogador: '))
    jogador['Partidas'] = int(input(f'Quantidade de partidas jogadas por {jogador["Nome"]}: '))
    gols.clear()
    for c in range(0, jogador['Partidas']):
        gols.append(int(input(f'Quantos gols na partida {c}? ')))
    jogador['Gols'] = gols.copy()
    jogador['Total'] = sum(gols)
    time.append(jogador.copy())
    print('=-' * 30)
    while True:
        resposta = input('Quer continuar? ').upper().strip()
        if resposta in 'SN':
            break
        print('ERRO! Por favor, digite apenas N ou S.')
    if resposta == 'N':
        break
print('No° ', end='')
for i in jogador.keys():
    print(f'{i:<15} ', end='')
print()
print('--' * 30)
for k, v in enumerate(time):
    print(f'{k:>3} ', end='')
    for d in v.values():
        print(f'{str(d):<15}', end='')
    print()
print('--' * 30)
while True:
    busca = int(input('Mostrar dados de qual jogador? (999 para parar) '))
    if busca == 999:
        break
    if busca >= len(time):
        print(f'ERRO! Não existe jogador com código {busca}!')
    else:
        print(f'Levantamento do Jogador {time[busca]["Nome"]}:')
        for i, g in enumerate(time[busca]["Gols"]):
            print(f'No jogo {i+1} fez {g} gols.')
    print('-=' * 30)
print('FIM DO PROGRAMA')
