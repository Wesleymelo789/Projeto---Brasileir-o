from menu_br import exibir_menu
from classificacao import exibir_classificacao, calcular_pontos_vitoria, calcular_pontos_empates
from cadastrar_times import carregando_times,cadastrar_time
from obtendo_time import obter_time_Lista

lista_time = carregando_times()

while True:
    exibir_menu()
    opcao = int(input('digite a opção desejada! '))
    if opcao == 1:
        nome = input('adicionar um time: ')
        if None == obter_time_Lista(lista_time,nome):
            print('time cadastrado com sucesso!')
            time_unico = {
                'nome' : nome,
                'vitorias': 0,
                'empates': 0,
                'derrotas': 0,
                'gols_marcados':0,
                'gols_sofridos': 0
            }
            lista_time.append(time_unico)
            cadastrar_time(lista_time)
        else:
            print('Já existe um time com esse mesmo nome, por favor cadastrar outro time')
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
        cadastrar_time(lista_time)
    elif opcao == 3:
        exibir_classificacao(lista_time)
    elif opcao == 0:
        break

