'''Pessoa 3 - Serviços - Paulo**
• `registrar_servico()`: pede a placa, verifica se o veículo existe, mostra os serviços disponíveis e registra com código único, valor, data de entrada e status "Em andamento"
• `consultar_servicos()`: pede a placa e mostra dados do veículo, código, descrição, data de entrada, valor e situação
• Um veículo pode ter vários serviços'''

'''Fluxo lógico de registrar_servico()
1. Identificar o veículo
   
   Solicitar a placa e procurar o veículo no cadastro.
2. Validar o cadastro
   
   Verificar se o veículo existe. Se não existir, informar e interromper o registro.
3. Apresentar as opções
   
   Mostrar os seis serviços e seus respectivos valores.
4. Receber a escolha
   
   Permitir que o usuário selecione um serviço e validar a opção.
5. Construir o registro
   
   Reunir código único, placa, descrição, valor, data e status.
6. Armazenar o registro
   
   Adicionar o novo serviço à lista de serviços.'''

from datetime import datetime

from dados import estado, servicos, status_andamento, formato_data, msg_sem_veiculos

from utils import buscar_veiculo_por_placa, normalizar_placa


def registrar_servico():
    
    placa = input("Insira a placa do veículo: ")
    placa = normalizar_placa(placa)
    
    if not estado["veiculos"]:
        print(msg_sem_veiculos)
        return
        
    veiculo = buscar_veiculo_por_placa(placa)

            
    if veiculo == None:
        print("Veículo não cadastrado!")
        return
        
        
    print("\n" + "=" * 50)
    print("\033[1;33mSERVIÇOS DISPONÍVEIS\033[m")
    print("=" * 50)
    
    for codigo, dados_servico in servicos.items():
        print(f"{codigo} - {dados_servico['descricao']} - R$ {dados_servico['valor']:.2f}")
    
    try:
        opcao = int(input("\nEscolha o serviço desejado: "))

    except ValueError:
        print("Opção inválida! Digite um número.")
        return
    
    if opcao not in servicos:
        print("Serviço não encontrado!")
        return
    
    servico_escolhido = servicos[opcao]
    
    novo_servico = {
        "codigo": estado["proximo_codigo_servico"],
        "placa": veiculo["placa"],
        "descricao": servico_escolhido["descricao"],
        "valor": servico_escolhido["valor"],
        "data_entrada": datetime.now().strftime(formato_data),
        "status": status_andamento,
        "data_conclusao": None
    }

    estado["servicos"].append(novo_servico)
    estado["proximo_codigo_servico"] += 1
    
    print("\n" + "=" * 50)
    print("\033[1;32mSERVIÇO REGISTRADO COM SUCESSO!\033[0m")
    print("=" * 50)
    print()
    print(f"Código: {novo_servico['codigo']}")
    print(f"Veículo: {veiculo['placa']}")
    print(f"Serviço: {novo_servico['descricao']}")
    print(f"Valor: R$ {novo_servico['valor']:.2f}")
    print(f"Data de entrada: {novo_servico['data_entrada']}")
    print(f"Status: {novo_servico['status']}")

'''Fluxo lógico de consultar_servicos()
1. Solicita e normaliza a placa.
2. Verifica se existem veículos cadastrados.
3. Busca o veículo.
4. Apresenta seus dados cadastrais.
5. Inicializa encontrou_servico = False.
6. Percorre todos os serviços registrados.
7. Compara a placa de cada serviço com a placa pesquisada.
8. Quando encontra correspondência, altera a variável para True e apresenta os dados.
9. Continua percorrendo a lista, pois podem existir vários serviços para o mesmo veículo.
10. Se não encontrar nenhum, apresenta uma mensagem informativa.'''

def consultar_servicos():
    
    placa = input("Insira a placa do veículo: ")
    placa = normalizar_placa(placa)
    
    if not estado["veiculos"]:
        print(msg_sem_veiculos)
        return
            
    veiculo = buscar_veiculo_por_placa(placa)
    
                
    if veiculo == None:
        print("Veículo não cadastrado!")
        return
    
    print("\n" + "=" * 50)
    print("\033[1;32mDADOS DO VEÍCULO\033[m]")
    print("=" * 50)
    print()
    print(f"Placa: {veiculo['placa']}")
    print(f"Marca: {veiculo['marca']}")
    print(f"Modelo: {veiculo['modelo']}")
    print(f"Ano: {veiculo['ano']}")
    
    encontrou_servico = False
    
    for servico in estado["servicos"]:
        if normalizar_placa(servico["placa"]) == placa:
            encontrou_servico = True
            
            print("\n" + "=" * 50)
            print("\033[1;32mDADOS DO SERVIÇO\033[m]")
            print("=" * 50)
            print()
            print(f"Código: {servico['codigo']}")
            print(f"Descrição: {servico['descricao']}")
            print(f"Data de entrada: {servico['data_entrada']}")
            print(f"Valor: R$ {servico['valor']:.2f}")
            print(f"Situação: {servico['status']}")
            
    if not encontrou_servico:
        print("\nNenhum serviço registrado para este veículo.")
            
            


    

    
    