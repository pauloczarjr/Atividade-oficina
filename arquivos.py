import csv
import json
import os

from dados import (
    estado,
    arquivo_json,
    tamanho_cpf,
    tamanho_placa,
    ano_minimo,
    ano_maximo,
    status_andamento,
    status_finalizado,
)
from utils import (
    buscar_cliente_por_cpf,
    buscar_veiculo_por_placa,
    normalizar_placa,
    data_atual,
)

# json


def salvar_json():
    with open(arquivo_json, "w", encoding="utf-8") as arquivo:
        json.dump(estado, arquivo, ensure_ascii=False, indent=4)
    print(f"Dados salvos com sucesso em '{arquivo_json}'!")


def carregar_json():
    caminho = input(f"Arquivo JSON [{arquivo_json}]: ").strip() or arquivo_json

    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        novos = {
            "clientes": list(dados["clientes"]),
            "veiculos": list(dados["veiculos"]),
            "servicos": list(dados["servicos"]),
        }
    except FileNotFoundError:
        print("Arquivo não encontrado!")
        return
    except (json.JSONDecodeError, KeyError, TypeError):
        print("Arquivo vazio ou em formato inválido!")
        return

    estado.update(novos)
    recalcular_proximos_codigos()
    print("Dados carregados com sucesso!")


def recalcular_proximos_codigos():
    for chave, lista in (
        ("cliente", "clientes"),
        ("veiculo", "veiculos"),
        ("servico", "servicos"),
    ):
        maior = 0
        for item in estado[lista]:
            if item["codigo"] > maior:
                maior = item["codigo"]
        estado[f"proximo_codigo_{chave}"] = maior + 1


# csv


def ler_csv(caminho):
    with open(caminho, "r", encoding="utf-8-sig", newline="") as arquivo:
        primeira = arquivo.readline()
        arquivo.seek(0)
        separador = ";" if primeira.count(";") > primeira.count(",") else ","
        leitor = csv.DictReader(arquivo, delimiter=separador)
        linhas = []
        for linha in leitor:
            linhas.append(
                {(k or "").strip().lower(): (v or "").strip() for k, v in linha.items()}
            )
        return linhas


def importar_clientes(linhas):
    ok = ignorados = 0
    for linha in linhas:
        cpf = linha.get("cpf", "").replace(".", "").replace("-", "")
        telefone = linha.get("telefone", "")
        nome = linha.get("nome", "")
        if (
            nome == ""
            or telefone == ""
            or not cpf.isdigit()
            or len(cpf) != tamanho_cpf
            or buscar_cliente_por_cpf(cpf)
        ):
            ignorados += 1
            continue
        estado["clientes"].append(
            {
                "codigo": estado["proximo_codigo_cliente"],
                "nome": nome,
                "telefone": telefone,
                "cpf": cpf,
            }
        )
        estado["proximo_codigo_cliente"] += 1
        ok += 1
    return ok, ignorados


def importar_veiculos(linhas):
    ok = ignorados = 0
    for linha in linhas:
        cpf = linha.get("cpf_cliente", "").replace(".", "").replace("-", "")
        cliente = buscar_cliente_por_cpf(cpf)
        placa = normalizar_placa(linha.get("placa", ""))
        marca, modelo = linha.get("marca", ""), linha.get("modelo", "")
        try:
            ano = int(linha.get("ano", ""))
        except ValueError:
            ano = 0
        if (
            cliente is None
            or len(placa) != tamanho_placa
            or not placa.isalnum()
            or buscar_veiculo_por_placa(placa)
            or marca == ""
            or modelo == ""
            or not ano_minimo <= ano <= ano_maximo
        ):
            ignorados += 1
            continue
        estado["veiculos"].append(
            {
                "codigo": estado["proximo_codigo_veiculo"],
                "codigo_cliente": cliente["codigo"],
                "marca": marca,
                "modelo": modelo,
                "ano": ano,
                "placa": placa,
            }
        )
        estado["proximo_codigo_veiculo"] += 1
        ok += 1
    return ok, ignorados


def importar_servicos(linhas):
    ok = ignorados = 0
    for linha in linhas:
        veiculo = buscar_veiculo_por_placa(linha.get("placa", ""))
        descricao = linha.get("descricao", "")
        try:
            valor = float(linha.get("valor", "").replace(",", "."))
        except ValueError:
            valor = -1
        if veiculo is None or descricao == "" or valor < 0:
            ignorados += 1
            continue
        finalizado = linha.get("status", "").lower() == status_finalizado.lower()
        data_entrada = linha.get("data_entrada") or data_atual()
        estado["servicos"].append(
            {
                "codigo": estado["proximo_codigo_servico"],
                "placa": veiculo["placa"],
                "descricao": descricao,
                "valor": valor,
                "data_entrada": data_entrada,
                "status": status_finalizado if finalizado else status_andamento,
                "data_conclusao": (linha.get("data_conclusao") or data_atual())
                if finalizado
                else None,
            }
        )
        estado["proximo_codigo_servico"] += 1
        ok += 1
    return ok, ignorados


def carregar_csv():
    print("\nColunas esperadas:")
    print("  clientes.csv : nome, telefone, cpf")
    print("  veiculos.csv : cpf_cliente, marca, modelo, ano, placa")
    print(
        "  servicos.csv : placa, descricao, valor, data_entrada, status, data_conclusao"
    )
    print("(Enter para usar o nome padrão; digite '-' para pular um arquivo)")

    etapas = (
        ("clientes", "clientes.csv", importar_clientes),
        ("veículos", "veiculos.csv", importar_veiculos),
        ("serviços", "servicos.csv", importar_servicos),
    )

    for nome, padrao, importar in etapas:
        caminho = input(f"CSV de {nome} [{padrao}]: ").strip() or padrao
        if caminho == "-":
            continue
        if not os.path.exists(caminho):
            print(f"  Arquivo '{caminho}' não encontrado, pulando.")
            continue
        try:
            ok, ignorados = importar(ler_csv(caminho))
        except (OSError, UnicodeDecodeError, csv.Error):
            print(f"  Não foi possível ler '{caminho}'.")
            continue
        print(
            f"{nome}: {ok} importado(s), {ignorados} ignorado(s) (inválidos ou duplicados)."
        )
