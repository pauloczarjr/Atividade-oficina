from datetime import datetime

from dados import estado, formato_data


def normalizar_placa(placa):
    return placa.strip().upper().replace("-", "").replace(" ", "")


def buscar_cliente_por_codigo(codigo):
    for cliente in estado["clientes"]:
        if cliente["codigo"] == codigo:
            return cliente
    return None


def buscar_veiculo_por_placa(placa):
    placa = normalizar_placa(placa)
    for veiculo in estado["veiculos"]:
        if veiculo["placa"] == placa:
            return veiculo
    return None


def buscar_servico_por_codigo(codigo):
    for servico in estado["servicos"]:
        if servico["codigo"] == codigo:
            return servico
    return None


def buscar_cliente_por_cpf(cpf):
    for cliente in estado["clientes"]:
        if cliente["cpf"] == cpf:
            return cliente
    return None


def data_atual():
    return datetime.now().strftime(formato_data)
