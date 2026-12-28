<p align="center">
  <img src="assets/amil-rpa-cover.svg" alt="Automação de processos para operações odontológicas" width="100%">
</p>

<h1 align="center">RPA · AMIL Odontológico</h1>

<p align="center">
  Protótipo em Python para planejar ciclos de relatórios odontológicos e consultar apólices elegíveis no Facilite.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10 ou superior">
  <img src="https://img.shields.io/badge/dependências-biblioteca%20padrão-2E8B57" alt="Sem dependências externas">
  <img src="https://img.shields.io/badge/status-protótipo%20funcional-F0A44B" alt="Status: protótipo funcional">
</p>

Este projeto explora a automação de uma rotina de gestão odontológica: organizar os relatórios por ciclo, competência, apólice e pasta de destino. A aplicação atual oferece uma interface de linha de comando, gera o plano de execução em JSON e tem um adaptador para consultar apólices no Facilite.

> **Escopo atual:** o planejamento e a consulta ao Facilite estão implementados. A autenticação no portal odontológico, os downloads e a gravação dos arquivos nas pastas de destino ainda não fazem parte do fluxo executável.

Projeto independente de portfólio; não é uma ferramenta oficial da AMIL.

## Visão do fluxo

<p align="center">
  <img src="assets/architecture.svg" alt="Diagrama do fluxo atual: planejamento de relatórios em JSON e consulta independente de apólices no Facilite" width="100%">
</p>

O diagrama distingue as duas operações disponíveis hoje. A consulta ao Facilite retorna uma lista resumida; conectar essa lista ao motor de planejamento depende da validação das regras de apólice central e da ordem dos contratos no portal.

## O que o protótipo faz

- Calcula competências a partir da data informada e do ciclo escolhido.
- Planeja os arquivos esperados e suas pastas de destino.
- No ciclo 1, planeja Conta Corrente Dental para a apólice central, Base de Beneficiários para cada contrato e relatório CSV.
- No ciclo 15, planeja relatório PDF para 12 competências.
- Consulta o endpoint do Facilite e filtra apólices AMIL Odonto ativas, empresariais e com acesso disponível.
- Mantém usuário e senha do portal em memória; as credenciais não são incluídas no JSON do plano nem na listagem resumida.

## Regras de planejamento

| Ciclo | Arquivos planejados | Competências | Destino do relatório |
| --- | --- | --- | --- |
| `1` | Conta Corrente Dental da apólice central; Base de Beneficiários para cada contrato; relatório CSV | 1 | `02 - Prêmio` |
| `15` | Relatório PDF | 12 | `04 - Dados adicionais (Relatórios de Sinistralidade)` |

As competências terminam dois meses antes da data informada. As pastas de Conta Corrente Dental e Base de Beneficiários são, respectivamente, `01 - Sinistro` e `03 - Base de Cadastro`.

## Tecnologias

- Python 3.10 ou superior
- Biblioteca padrão do Python (`argparse`, `dataclasses`, `datetime`, `json` e `urllib`)
- Os comandos documentados não exigem pacotes de terceiros

## Como executar

Com Python 3.10 ou superior instalado, não é necessário instalar dependências externas. Gere uma prévia do ciclo 1:

```powershell
py -3.10 -m amil_odonto --data 2026-12-08 --ciclo 1
```

Gere uma prévia do ciclo 15:

```powershell
py -3.10 -m amil_odonto --data 2026-12-15 --ciclo 15
```

Os comandos imprimem o plano em JSON no terminal. O exemplo padrão usa um cadastro fictício para demonstração.

### Planejar outro cliente

Passe os dados do cliente em conjunto. Repita `--contrato` na mesma ordem usada no Portal Empresa e inclua a apólice central na lista:

```powershell
py -3.10 -m amil_odonto `
  --data 2026-12-08 `
  --ciclo 1 `
  --cliente "Cliente Exemplo" `
  --cnpj "00.000.000/0000-00" `
  --apolice-central 1002 `
  --contrato 1001 `
  --contrato 1002
```

O comando valida os dados obrigatórios, evita contratos repetidos e exige que a apólice central esteja entre os contratos informados.

### Consultar apólices no Facilite

Se o endpoint exigir o cabeçalho `Authorization`, defina o valor esperado no ambiente antes de consultar:

```powershell
$env:FACILITE_AUTHORIZATION = "Bearer <seu-token>"
py -3.10 -m amil_odonto --listar-facilite
```

O comando faz uma consulta HTTPS e imprime cliente, apólice e disponibilidade do acesso. Não passe credenciais diretamente na linha de comando. A autenticação e os valores de status aceitos pelo endpoint ainda precisam ser validados com o Facilite.

## Estrutura do projeto

```text
.
├── amil_odonto/
│   ├── application.py   # argumentos da CLI e saída JSON
│   ├── facilite.py      # consulta e filtragem de apólices
│   ├── models.py        # cliente, acesso e competências
│   └── services.py      # regras de planejamento dos ciclos
├── assets/
│   ├── amil-rpa-cover.svg
│   └── architecture.svg
├── main.py              # ponto de entrada alternativo
├── README.md
└── requirements.txt
```

## Próximas etapas

1. Validar autenticação, resposta e critérios de elegibilidade com o Facilite.
2. Confirmar como identificar a apólice central e preservar a ordem dos contratos.
3. Integrar o planejamento à automação do portal odontológico.
4. Implementar downloads, organização por cliente e gravação nas pastas de destino.
5. Registrar resultados e falhas sem expor credenciais ou dados sensíveis.

## Publicação no GitHub

Os documentos de mapeamento (`.docx`) permanecem no ambiente local e são ignorados pelo Git. O exemplo de cliente no código é fictício. Antes de publicar, revise alterações locais e confirme que nenhum dado real, token ou arquivo operacional foi adicionado ao repositório.
