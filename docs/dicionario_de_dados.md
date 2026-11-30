# Dicionário de dados — `export_helpdesk_2025.csv`

> ⚠️ **Dados 100% fictícios**, gerados pelo script `src/gerar_dados.py` (empresa fictícia "Nexo Indústria S.A."). Nenhum dado real ou confidencial foi usado.

- **Formato:** CSV com separador `;` e codificação UTF-8
- **Período:** 01/01/2025 a 31/12/2025
- **Linhas:** cerca de 13,1 mil (incluindo duplicatas de propósito)
- **Granularidade:** 1 linha = 1 chamado

| Coluna | Tipo | Descrição | Exemplo |
|---|---|---|---|
| `numero_chamado` | texto | Identificador único do chamado | CH2025000001 |
| `data_abertura` | data/hora | Quando o chamado foi aberto | 01/01/2025 08:24 |
| `data_primeira_resposta` | data/hora | Primeira resposta de um atendente (base do TPR) | 01/01/2025 08:27 |
| `data_resolucao` | data/hora | Quando foi resolvido (vazio se em aberto ou cancelado) | 01/01/2025 08:30 |
| `status` | texto | Resolvido, Em aberto ou Cancelado | Resolvido |
| `canal` | texto | Chatbot, E-mail, Teams ou Portal Helpdesk | Chatbot |
| `prioridade` | texto | Crítica, Alta, Média ou Baixa | Média |
| `categoria` | texto | Tipo de solicitação (10 categorias) | Senha e desbloqueio |
| `equipe` | texto | Equipe responsável pela solução | N1 Atendimento |
| `atendente` | texto | Atendente responsável (nome fictício) | Ana Ribeiro |
| `empresa` | texto | Empresa do grupo que abriu o chamado | Nexo Baterias |
| `area_solicitante` | texto | Área do cliente interno | Financeiro |
| `escalonado` | Sim/Não | Se o chamado precisou ir para outro nível | Não |
| `reaberto` | Sim/Não | Se o chamado voltou depois de fechado | Não |
| `nota_satisfacao` | inteiro 1–5 | Nota do cliente (vazio = não respondeu a pesquisa) | 5 |

## Regras de SLA (prazo de resolução, em horas corridas)

| Prioridade | Prazo |
|---|---|
| Crítica | 4 h |
| Alta | 8 h |
| Média | 24 h |
| Baixa | 48 h |

> Simplificação do projeto: o prazo é contado em horas corridas, sem descontar noites e fins de semana.

## Definição dos KPIs

| KPI | Fórmula |
|---|---|
| **TPR** – Tempo de Primeira Resposta | média de (`data_primeira_resposta` − `data_abertura`) |
| **TMA** – Tempo Médio de Atendimento | média de (`data_resolucao` − `data_abertura`) dos resolvidos |
| **FCR** – Resolução no 1º Contato | % de resolvidos com `escalonado` = Não **e** `reaberto` = Não |
| **% SLA** | % de resolvidos com tempo de resolução ≤ prazo da prioridade |
| **CSAT** | % de notas 4 ou 5 entre as respostas válidas |
| **Backlog** | quantidade de chamados com `status` = Em aberto |
| **Taxa de reabertura** | % de resolvidos com `reaberto` = Sim |
