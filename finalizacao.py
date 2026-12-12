from dados import estado, servicos, status_andamento, status_finalizado
from utils import data_atual
import pandas as pd


def finalizar_servico(codigo: int):
    try:
        lista_servicos = estado.get('servicos')

        try: codigo = int(codigo)
        except: raise TypeError("\nCódigo inválido! Tente novamente!")

        if codigo > len(servicos) or codigo < 1:
            raise ValueError('\nCódigo inválido! Tente novamente!')
        else:
            for s in lista_servicos:
                if servicos[codigo]['descricao'] == s['descricao'] and s[
                    'status'
                ] == status_andamento:
                    s.update({'status': status_finalizado})
                    s.update({'data': data_atual()})
                    print("\nServiço finalizado com sucesso!")
                    break
                elif servicos[codigo]['descricao'] == s['descricao'] and s[
                    'status'
                ] == status_finalizado:
                    print(
                        '\nNão foi possível completar a operação, pois o serviço já '
                        'foi '
                        'finalizado anteriormente!',
                    )
                    break
            else:
                print(
                    "\nO código de serviço não foi encontrado ou não existe, "
                    "tente novamente!",
                )
    except (ValueError, TypeError) as erro:
        print(str(erro))


def faturamento():
    qtd_servicos_andamento, qtd_servicos_finalizados = (
        quantidade_andamento_e_finalizados()
    )
    qtd_total = qtd_servicos_andamento + qtd_servicos_finalizados
    valor_andamento, valor_finalizados = valor_andamento_e_finalizado()
    valor_total = valor_finalizados

    resumo = pd.DataFrame({
        'DESCRIÇÃO |': ["Em Andamento |", "Finalizados |", "Totais |"],
        'QUANTIDADE |': [
            f'{qtd_servicos_andamento} |',
            f'{qtd_servicos_finalizados} |',
            f'{qtd_total} |',
        ],
        'VALORES |': [
            f"R$ {valor_andamento:.2f} |".replace(".", ","),
            f"R$ {valor_finalizados:.2f} |".replace(".", ","),
            f"R$ {valor_total:.2f} |".replace(".", ","),
        ],
    })
    print("\n=========== Faturamento total ===========")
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
            if s['status'] == status_andamento and s['descricao'] == servicos[i + 1][
                'descricao'
            ]:
                valor_andamento += float(servicos[i + 1]['valor'])
            elif s['status'] == status_finalizado and s['descricao'] == servicos[i + 1][
                'descricao'
            ]:
                valor_finalizado += float(servicos[i + 1]['valor'])
    return valor_andamento, valor_finalizado


finalizar_servico(1)
finalizar_servico(2)
finalizar_servico(3)
finalizar_servico(4)
finalizar_servico(1)
finalizar_servico(7)
finalizar_servico("8")
finalizar_servico('a')
finalizar_servico('b')

faturamento()
