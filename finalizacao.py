from pandas.core.computation import align

from dados import estado, servicos, status_andamento, status_finalizado
import pandas as pd

def finalizar_servico(codigo):
    servicos = estado.get('servicos')
    for servico in servicos:
        if servico['codigo'] == servico:
            servico[status_andamento].update('status', status_finalizado)
            servico['data'].update('data', 'data-nova')
            print("\nServiço finalizado com sucesso!")
        else:
            print("O código de serviço não foi encontrado ou não existe, tente novamente!")

def faturamento():
    qtd_servicos_andamento, qtd_servicos_finalizados = quantidade_andamento_e_finalizados()
    qtd_total = qtd_servicos_andamento + qtd_servicos_finalizados
    valor_andamento, valor_finalizados = valor_andamento_e_finalizado()
    valor_total = valor_finalizados

    resumo = pd.DataFrame({
        'DESCRIÇÃO' : ["Em andamento", "Finalizados", "Totais"],
        'QUANTIDADE' : [qtd_servicos_andamento, qtd_servicos_finalizados, qtd_total],
        'VALORES' : [f"R$ {valor_andamento:.2f}", f"R$ {valor_finalizados:.2f}", f"R$ {valor_total:.2f}"]
    })
    print("\nFaturamento total:\n")
    print(resumo.to_string(index=False, justify='left'))
    print(resumo.to_string(index=False, justify='center'))
    print(resumo.to_string(index=False))

def quantidade_andamento_e_finalizados():
    qtd_andamento = 0
    qtd_finalizados = 0
    for servico in estado['servicos']:
        if servico['status'] == status_andamento:
            qtd_andamento += 1
        else:
            qtd_finalizados += 1
    return qtd_andamento, qtd_finalizados

def valor_andamento_e_finalizado():
    valor_andamento = 0.0
    valor_finalizado = 0.0
    for s in estado['servicos']:
        for i in range(len(servicos)):
            if s['status'] == status_andamento and s['descricao'] == servicos[i]['descricao']:
                valor_andamento += float(servicos[i]['valor'])
            elif s['status'] == status_finalizado and s['descricao'] == servicos[i]['descricao']:
                valor_finalizado += float(servicos[i]['valor'])
    return valor_andamento, valor_finalizado

faturamento()
