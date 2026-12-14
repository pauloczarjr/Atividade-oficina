import csv
import json
import os

from dados import (
    estado, arquivo_json, tamanho_cpf, tamanho_placa,
    ano_minimo, ano_maximo, status_andamento, status_finalizado,
)
from utils import (
    buscar_cliente_por_cpf, buscar_veiculo_por_placa, normalizar_placa, data_atual,
)

#json


def salvar_json():
    with open(arquivo_json, "w") as arquivo_aberto:
        json.dump(estado, arquivo_aberto)
    print("Dados salvos com sucesso!")


def carregar_json():
    with open(arquivo_json, "r") as arquivo_aberto:
        dados = json.load(arquivo_aberto)
        estado["clientes"] = dados["clientes"]
        estado["veiculos"] = dados["veiculos"]
        estado["servicos"] = dados["servicos"]
        estado["proximo_codigo_cliente"] = dados["proximo_codigo_cliente"]
        estado["proximo_codigo_veiculo"] = dados["proximo_codigo_veiculo"]
        estado["proximo_codigo_servico"] = dados["proximo_codigo_servico"]
        print("Dados carregados com sucesso!")


def recalcular_proximos_codigos():
    maior_codigo_cliente = 0
    for cliente in estado["clientes"]:
        if cliente["codigo"] > maior_codigo_cliente:
            maior_codigo_cliente = cliente["codigo"]

#csv

    maior_codigo_veiculo = 0
    for veiculo in estado["veiculos"]:
        if veiculo["codigo"] > maior_codigo_veiculo:
            maior_codigo_veiculo = veiculo["codigo"]

    estado["proximo_codigo_veiculo"] = maior_codigo_veiculo + 1

    maior_codigo_servico = 0
    for servico in estado["servicos"]:
        if servico["codigo"] > maior_codigo_servico:
            maior_codigo_servico = servico["codigo"]

    estado["proximo_codigo_servico"] = maior_codigo_servico + 1
