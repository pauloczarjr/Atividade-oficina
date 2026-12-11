# Sistema de Gestão da Oficina Mecânica

Sistema em Python para gerenciar uma oficina mecânica: cadastro de clientes e veículos, registro e finalização de serviços, controle de faturamento e exportação/importação de dados.

Atividade prática em grupo da unidade curricular **Fundamentos de Dados e Lógica de Programação**.

## Funcionalidades

- Cadastro de clientes (código automático, nome, telefone e CPF)
- Cadastro de veículos vinculados a um cliente (marca, modelo, ano e placa)
- Registro de serviços por placa, com data de entrada, valor e status
- Listagem de veículos
- Consulta de serviços por placa
- Finalização de serviços, com data de conclusão
- Relatório de faturamento (somente serviços finalizados contam como recebido)
- Salvar os dados em arquivo JSON e carregar a partir de JSON ou CSV

## Requisitos

- Python 3.13 ou superior
- Nenhuma biblioteca externa (apenas módulos da biblioteca padrão: `json`, `csv`, `datetime`)

## Como executar

```bash
git clone <link-do-repositorio>
cd oficina-mecanica
python main.py
```

## Menu principal

```
========================================
 OFICINA MECÂNICA
========================================
1 - Cadastro de Cliente
2 - Cadastro de Veículo
3 - Registrar Serviço
4 - Listar Veículos
5 - Consultar Serviços
6 - Finalizar Serviço
7 - Faturamento
8 - Salvar dados (JSON)
9 - Carregar dados (JSON ou CSV)
0 - Sair do Programa
========================================
```

> As opções 8 e 9 foram acrescentadas para atender ao requisito de exportação e importação.

## Serviços e valores

| Código | Serviço | Valor |
|---|---|---|
| 1 | Troca de óleo | R$ 180,00 |
| 2 | Alinhamento | R$ 100,00 |
| 3 | Balanceamento | R$ 80,00 |
| 4 | Revisão completa | R$ 450,00 |
| 5 | Troca de pastilhas de freio | R$ 250,00 |
| 6 | Diagnóstico eletrônico | R$ 120,00 |

## Regras de negócio

- Não é permitido cadastrar cliente com nome ou telefone vazio.
- Não é permitido cadastrar dois clientes com o mesmo CPF.
- Só é possível cadastrar veículo para um cliente já cadastrado.
- Não é permitido cadastrar duas vezes a mesma placa.
- O ano do veículo é validado.
- Só é possível registrar serviço para veículo cadastrado.
- Todo serviço novo começa com o status "Em andamento".
- Um serviço já finalizado não pode ser finalizado novamente.
- Apenas serviços finalizados entram no faturamento recebido.

## Estrutura do projeto

```
oficina-mecanica/
├── main.py          # menu principal e laço do programa
├── dados.py         # constantes e estado compartilhado
├── utils.py         # funções de busca e validação reutilizadas
├── clientes.py      # cadastro de clientes
├── veiculos.py      # cadastro de veículos
├── servicos.py      # registrar e consultar serviços
├── finalizacao.py   # finalizar serviço e faturamento
├── listagem.py      # listar veículos
├── arquivos.py      # exportar e importar (JSON e CSV)
├── README.md
└── .gitignore
```

## Organização do código

- `dados.py` guarda as constantes (serviços, valores, status) e o dicionário `estado`, compartilhado entre os módulos. Ele não importa nenhum outro arquivo, o que evita import circular.
- `utils.py` importa apenas de `dados.py`.
- Os demais arquivos importam de `dados.py` e `utils.py` e apenas **definem funções**.

### Estrutura dos dados

```python
cliente = {"codigo", "nome", "telefone", "cpf"}
veiculo = {"codigo", "codigo_cliente", "marca", "modelo", "ano", "placa"}
servico = {"codigo", "placa", "descricao", "valor","data_entrada", "status", "data_conclusao"}
```

## Exportação e importação

- **Salvar:** grava clientes, veículos e serviços em um arquivo JSON (`oficina.json`).
- **Carregar:** lê os dados de um arquivo `.json` ou `.csv`.
- Ao carregar, os próximos códigos automáticos são recalculados (maior código existente + 1), evitando códigos repetidos.

## Divisão de tarefas

| Integrante | Responsabilidade | Arquivos |
|---|---|---|
| Pessoa 1 (Matheus) | Estrutura base, menu, integração e README | `main.py`, `dados.py`, `utils.py`, `README.md` |
| Pessoa 2 (Geovane) | Cadastro de clientes e veículos | `clientes.py`, `veiculos.py` |
| Pessoa 3 (Paulo) | Registrar e consultar serviços | `servicos.py` |
| Pessoa 4 (Yan) | Finalizar serviço e faturamento | `finalizacao.py` |
| Pessoa 5 (Victor) | Listagem de veículos e arquivos | `listagem.py`, `arquivos.py` |

## Integrantes

| [![Geovane](https://github.com/geovanestumpf-hash.png?size=120)](https://github.com/geovanestumpf-hash) | [![Matheus](https://github.com/MatheusdaSSantos.png?size=120)](https://github.com/MatheusdaSSantos) | [![Paulo](https://github.com/pauloczarjr.png?size=120)](https://github.com/pauloczarjr) | [![Victor](https://github.com/vwatkins89.png?size=120)](https://github.com/vwatkins89) | [![Yan](https://github.com/YanYMO.png?size=120)](https://github.com/YanYMO) |
| :---: | :---: | :---: | :---: | :---: |
| **Geovane** | **Matheus** | **Paulo** | **Victor** | **Yan** |
| [@geovanestumpf-hash](https://github.com/geovanestumpf-hash) | [@MatheusdaSSantos](https://github.com/MatheusdaSSantos) | [@pauloczarjr](https://github.com/pauloczarjr) | [@vwatkins89](https://github.com/vwatkins89) | [@YanYMO](https://github.com/YanYMO) |
