def obter_time_Lista(lista_time,nome):
    for time in lista_time:
        if time.get('nome') == nome:
            return time
    return None