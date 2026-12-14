from dados import estado, msg_sem_veiculos


def listar_veiculos():
    veiculos = estado["veiculos"]
    if veiculos == []:
        print(msg_sem_veiculos)
    else:
        for veiculo in veiculos:
            print(
                veiculo["codigo"],
                veiculo["marca"],
                veiculo["modelo"],
                veiculo["ano"],
                veiculo["placa"],
            )
