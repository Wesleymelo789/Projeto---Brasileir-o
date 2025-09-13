def exibir_classificacao(lista_time):
    print('=== CLASSIFICAÇÃO ===')
    print('Pos  Time       Pts  V   E   D   GP   GC   SG ')
    for time_unico in lista_time:
            v= time_unico.get('vitorias')
            e = calcular_pontos_empates(time_unico)
            pontos = calcular_pontos_vitoria(time_unico)
            d= time_unico.get('derrotas')
            GP= time_unico.get('gols_marcados')
            GC= time_unico.get('gols_sofridos')
            SG = GP - GC
            print(f'{time_unico.get('nome')} {pontos}  {v}   {e}   {d}   {GP}   {GC}   {SG}')

def calcular_pontos_vitoria(time):
    return time['vitorias'] * 3 + time['empates']

def calcular_pontos_empates(time):
    return time['empates'] + 1

