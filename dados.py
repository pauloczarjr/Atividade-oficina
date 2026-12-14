from datetime import date

status_andamento = "Em andamento"
status_finalizado = "Finalizado"

servicos = {
    1: {"descricao": "Troca de óleo", "valor": 180.00},
    2: {"descricao": "Alinhamento", "valor": 100.00},
    3: {"descricao": "Balanceamento", "valor": 80.00},
    4: {"descricao": "Revisão completa", "valor": 450.00},
    5: {"descricao": "Troca de pastilhas de freio", "valor": 250.00},
    6: {"descricao": "Diagnóstico eletrônico", "valor": 120.00},
}

ano_minimo = 1900
ano_maximo = date.today().year + 1
tamanho_cpf = 11
tamanho_placa = 7

arquivo_json = "oficina.json"
formato_data = "%d/%m/%Y %H:%M"

msg_sem_veiculos = "Não existem veículos cadastrados!"
msg_servico_finalizado = "Serviço finalizado com sucesso!"

estado = {
    "clientes": [],  # {"codigo", "nome", "telefone", "cpf"}
    "veiculos": [],  # {"codigo", "codigo_cliente", "marca", "modelo", "ano", "placa"}
    "servicos": [],  # {"codigo", "placa", "descricao", "valor","data_entrada", "status", "data_conclusao"}
    "proximo_codigo_cliente": 1,
    "proximo_codigo_veiculo": 1,
    "proximo_codigo_servico": 1,
}
