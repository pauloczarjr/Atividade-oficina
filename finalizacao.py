import pandas as pd

from dados import estado, servicos, status_andamento, status_finalizado
from utils import data_atual


def finalizar_servico():
    lista = estado["servicos"] or []
    while True:
        try:
            codigo = int(
                input(
                    "\nDigite o código do serviço que deseja finalizar ou [0] para "
                    "sair: "
                )
            )
        except ValueError:
            print("Código inválido! Digite um número inteiro.")
            continue

        if codigo == 0:
            print("Saindo...")
            break

        servico = None
        for item in lista:
            if item["codigo"] == codigo:
                servico = item
                break
        if servico is None:
            print(
                "O código de serviço não foi encontrado ou não existe, "
                "tente novamente!",
            )
            continue

        status = servico["status"]

        if status == status_andamento:
            servico.update(
                {
                    "status": status_finalizado,
                    "data": data_atual(),
                }
            )
            print("Serviço finalizado com sucesso!")
            continue
        elif status == status_finalizado:
            print(
                "Não foi possível completar a operação, pois o serviço "
                "já foi finalizado anteriormente!",
            )
            continue


def faturamento():
    qtd_servicos_andamento, qtd_servicos_finalizados = (
        quantidade_andamento_e_finalizados()
    )
    qtd_total = qtd_servicos_andamento + qtd_servicos_finalizados
    valor_andamento, valor_finalizados = valor_andamento_e_finalizado()
    valor_total = valor_finalizados

    resumo = pd.DataFrame(
        {
            "DESCRIÇÃO |": ["Em Andamento |", "Finalizados |", "Totais |"],
            "QUANTIDADE |": [
                f"{qtd_servicos_andamento} |",
                f"{qtd_servicos_finalizados} |",
                f"{qtd_total} |",
            ],
            "VALORES |": [
                f"R$ {valor_andamento:.2f} |".replace(".", ","),
                f"R$ {valor_finalizados:.2f} |".replace(".", ","),
                f"R$ {valor_total:.2f} |".replace(".", ","),
            ],
        }
    )
    print("\n=========== Faturamento total ===========")
    print(resumo.to_string(index=False))


def quantidade_andamento_e_finalizados():
    qtd_andamento = 0
    qtd_finalizados = 0
    for servico in estado["servicos"]:
        if servico["status"] == status_andamento:
            qtd_andamento += 1
        else:
            qtd_finalizados += 1
    return qtd_andamento, qtd_finalizados


def valor_andamento_e_finalizado():
    valor_andamento = 0.0
    valor_finalizado = 0.0
    for s in estado["servicos"]:
        for i in range(len(servicos)):
            if (
                s["status"] == status_andamento
                and s["descricao"] == servicos[i + 1]["descricao"]
            ):
                valor_andamento += float(servicos[i + 1]["valor"])
            elif (
                s["status"] == status_finalizado
                and s["descricao"] == servicos[i + 1]["descricao"]
            ):
                valor_finalizado += float(servicos[i + 1]["valor"])
    return valor_andamento, valor_finalizado


finalizar_servico()
