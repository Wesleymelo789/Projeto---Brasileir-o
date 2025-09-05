lista_time = []
while True:
    print(f'--- BRASILEIRÃO CLI ---')
    print('1 - Adicionar time ')
    print('2 - Adicionar resultado de um jogo ')
    print('3 - Ver classificação ')
    print('0 - Sair')
    opcao = int(input('digite a opção desejada! '))
    if opcao == 1:
        time_unico = {
            'nome' : input('adicionar um time: '),
            'vitorias': 0,
            'empates': 0,
            'derrotas': 0,
            'gols_marcados':0,
            'gols_sofridos': 0
        }
        lista_time.append(time_unico)
    elif opcao == 2:
        print('adicionar um resultado de um jogo ')
        time_mandante = input('adicionar um mandante de um jogo ')
        time_visitante = input('adicionar um visitante de um jogo ')
        gols_mandante = int(input('digite os gols do mandante! '))
        gols_visitante = int(input('digite os gols do visitante! '))
        if gols_mandante > gols_visitante:
            for time in lista_time:
                if time.get('nome') == time_mandante:
                    time['vitorias'] = time['vitorias'] +1
                    time['gols_marcados'] = time['gols_marcados'] + gols_mandante
                    time['gols_sofridos'] = time['gols_sofridos'] + gols_visitante
                elif time.get('nome') == time_visitante:
                        time['derrotas'] = time['derrotas'] + 1
                        time['gols_marcados'] = time['gols_marcados'] + gols_visitante
                        time['gols_sofridos'] = time['gols_sofridos'] + gols_mandante
            print(f'Time {time_mandante} ganhou +3 pontos')
        elif gols_visitante > gols_mandante:
            for time in lista_time:
                if time.get('nome') == time_visitante:
                    time['vitorias'] = time['vitorias'] +1
                    time['gols_marcados'] = time['gols_marcados'] + gols_visitante
                    time['gols_sofridos'] = time['gols_sofridos'] + gols_mandante
                elif time.get('nome') == time_visitante:
                        time['derrotas'] = time['derrotas'] + 1
                        time['gols_marcados'] = time['gols_marcados'] + gols_mandante
                        time['gols_sofridos'] = time['gols_sofridos'] + gols_visitante
            print(f'Time {time_visitante} ganhou +3 pontos')
        else:
            for time in lista_time:
                if time.get('nome') == time_mandante or time.get('nome')== time_visitante:
                    time['empates'] = time['empates'] + 1
                    time['gols_marcados'] = time['gols_marcados'] + gols_mandante
                    time['gols_sofridos'] = time['gols_sofridos'] + gols_visitante
            print(f'Empate! {time_mandante} e {time_visitante} ganharam +1 ponto cada')

    elif opcao == 3:
        print('=== CLASSIFICAÇÃO ===')
        print('Pos  Time                      Pts  V   E   D   GP   GC   SG ')
        for time_unico in lista_time:
            v= time_unico.get('vitorias')
            e = time_unico.get('empates')
            pontos = v * 3 + e
            d= time_unico.get('derrotas')
            GP= time_unico.get('gols_marcados')
            GC= time_unico.get('gols_sofridos')
            SG = GP - GC
            print(f'{time_unico.get('nome')} {pontos}  {v}   {e}   {d}   {GP}   {GC}   {SG}')
    elif opcao == 0:
        break
