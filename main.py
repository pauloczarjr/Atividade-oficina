from clientes import cadastrar_cliente
from veiculos import cadastrar_veiculo
from servicos import registrar_servico, consultar_servicos
from finalizacao import finalizar_servico, faturamento
from listagem import listar_veiculos
from arquivos import salvar_json, carregar_json, carregar_csv


def exibir_menu():
    print("=" * 40)
    print(" OFICINA MECÂNICA")
    print("=" * 40)
    print("1 - Cadastro de Cliente")
    print("2 - Cadastro de Veículo")
    print("3 - Registrar Serviço")
    print("4 - Listar Veículos")
    print("5 - Consultar Serviços")
    print("6 - Finalizar Serviço")
    print("7 - Faturamento")
    print("8 - Salvar dados (JSON)")
    print("9 - Carregar dados (JSON ou CSV)")
    print("0 - Sair do Programa")
    print("=" * 40)


def carregar_dados():
    print("\nFormato do arquivo:")
    print("1 - JSON")
    print("2 - CSV")
    formato = input("Escolha o formato: ").strip()

    if formato == "1":
        carregar_json()
    elif formato == "2":
        carregar_csv()
    else:
        print("Formato inválido!")


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_cliente()
        elif opcao == "2":
            cadastrar_veiculo()
        elif opcao == "3":
            registrar_servico()
        elif opcao == "4":
            listar_veiculos()
        elif opcao == "5":
            consultar_servicos()
        elif opcao == "6":
            finalizar_servico()
        elif opcao == "7":
            faturamento()
        elif opcao == "8":
            salvar_json()
        elif opcao == "9":
            carregar_dados()
        elif opcao == "0":
            print("Encerrando o programa...")
            break
        else:
            print("Opção inválida! Digite um número do menu.")
        print()


if __name__ == "__main__":
    main()
