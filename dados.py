status_andamento = "em andamento"
status_finalizado = "finalizado"
ano_minimo = 1900
arquivo_json = "oficina.json"

servicos = {
    1: ("troca de óleo", 180.00),
    2: ("alinhamento", 100.00),
    3: ("balanceamento", 80.00),
    4: ("revisão completa", 450.00),
    5: ("troca de pastilhas de freio", 250.00),
    6: ("diagnóstico eletrônico", 120.00),
}

estado = {
    "clientes": [],         #{"codigo", "nome", "telefone", "cpf"}
    "veiculos": [],         #{"codigo", "codigo_cliente", "marca", "modelo", "ano", "placa"}
    "servicos": [],         #{"codigo", "placa", "descricao", "valor", "data_entrada", "status", "data_conclusao"}
    "proximo_codigo_cliente": 1,
    "proximo_codigo_veiculo": 1,
    "proximo_codigo_servico": 1,
}
