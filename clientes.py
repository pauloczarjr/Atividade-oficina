"""
Geovane - Clientes e veículos - Geovane**
1. `cadastrar_cliente()`: código automático, nome e telefone obrigatórios, CPF não pode repetir
"""

from dados import estado, tamanho_cpf


def cadastrar_cliente():
    des_menu = 40
    print("=" * des_menu)
    print("         CADASTRO DE CLIENTES")
    print("=" * des_menu)
    print("Nome e telefone são obrigatórios!")

    def nome():
        while True:
            try:
                nome = str(input("Digite o nome do cliente: ")).strip()
            except ValueError:
                print("Nome inválido!")
                continue

            if nome == "":
                print("Nome não pode ser cadastrado vazio, cadastro obrigatório!")
            else:
                print("Nome cadastrado com sucesso!")
                return nome

    def telefone():
        while True:
            try:
                telefone = int(input("Digite o telefone (Somente números): "))
            except ValueError:
                print("Número inválido!")
                continue

            if telefone == "":
                print("Telefone não pode ser cadastrado vazio, cadastro obrigatório!")
            else:
                print("Telefone cadastrado com sucesso!")
                return telefone

    def cpf():
        while True:
            cpf = input("Digite o CPF sem pontos: ").strip()

            if not cpf.isdigit() or len(cpf) != tamanho_cpf:
                print("CPF inválido!")
            elif any(c["cpf"] == cpf for c in estado["clientes"]):
                print("Já existe cliente com esse CPF cadastrado!")
            else:
                return cpf

    def codigo():
        estado["proximo_codigo_cliente"] +=1
        codigo = estado["proximo_codigo_cliente"]
        return codigo

    codigo = codigo()
    nome = nome()
    telefone = telefone()
    cpf = cpf()

    cliente = {"codigo": codigo, "nome": nome, "telefone": telefone, "cpf": cpf}
    estado["clientes"].append(cliente)
    print(f"Cliente cadastrado com sucesso! Código: {codigo}")
