"""
2. `cadastrar_veiculo()`: código automático, cliente precisa existir, placa não pode repetir,
validar o ano
3. Um cliente pode ter vários veículos
"""

from dados import ano_maximo, ano_minimo, estado
from utils import buscar_cliente_por_codigo


def cadastro_veiculo():

    def cod_veiculo():  # Gera o código do veículo.
        cod_veiculo = estado["proximo_codigo_veiculo"]
        cod_veiculo += 1
        return cod_veiculo

    def cliente():  # Pesquisa o cliente e retorna o código dele.
        while True:
            try:
                cod_cliente = int(input("Digite o código do cliente: "))
            except ValueError:
                print("Caractere inválido, somente números!")

            if buscar_cliente_por_codigo(cod_cliente) == None:
                print("Cliente não cadastrado na base!")
            else:
                print("Cliente cadastrado!")
                return cod_cliente

    def placa():
        while True:
            try:
                placa = input("Digite a placa do veículo: ")

                if len(placa) != 7:
                    raise ValueError(
                        "Você digitou quantidade de dígitos diferente de 7."
                    )
                print(f"Placa {placa.upper()} registrada com sucesso!")

            except ValueError:
                print(
                    "Erro: a placa foi digitada com dígitos a mais. Use apenas 7 dígitos."
                )

            if any(p["veiculos"] == placa for p in estado["veiculos"]):
                print("Placa já cadastrada na base de dados!")
            else:
                return placa

    def marca_modelo():
        while True:
            marca = input("Digite a marca do veículo: ").strip()
            modelo = input("Digite o modelo do veículo: ").strip()
            return marca, modelo

    def ano():
        while True:
            try:
                ano = int(input("Digite o ano de fabricação do veículo: "))
            except ValueError:
                print("Você usou caracteres inválidos!")

            if ano > ano_maximo:
                print(f"O ano do veículo não pode ser maior do que {ano_maximo}.")
            elif ano < ano_minimo:
                print(f"O ano do veículo não pode ser menor do que {ano_minimo}.")
            else:
                return ano

    placa = placa()
    cod_veiculo = cod_veiculo()
    cod_cliente = cliente()
    marca, modelo = marca_modelo()
    ano = ano()

    veiculo = {
        "cod_veiculo": cod_veiculo,
        "codigo_cliente": cod_cliente,
        "marca": marca,
        "modelo": modelo,
        "ano": ano,
        "placa": placa,
    }
    estado["veiculos"].append(veiculo)

    print(f"Veículo cadastrado com sucesso! Código: {cod_veiculo}")


cadastro_veiculo()
