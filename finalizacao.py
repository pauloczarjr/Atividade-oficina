from dados import estado, status_andamento, status_finalizado

def finalizar_servico(codigo):
    servicos = estado.get('servicos')
    for servico in servicos:
        if servico['codigo'] == servico:
            servico[status_andamento].update('status', status_finalizado)
            servico['data'].update('data', 'data-nova')







