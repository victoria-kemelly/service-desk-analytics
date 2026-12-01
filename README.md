# 📊 Service Desk Analytics: onde está o gargalo do SLA?

> **Resumo:** analisei cerca de 13 mil chamados de uma central de TI e descobri que **2 das 10 categorias (ERP) concentram 57% dos atrasos** e que **chamados abertos na sexta à tarde respondem por 33% dos estouros de SLA**. Com 4 recomendações, a central pode sair de **87,1%** para cerca de **90,9%**, batendo a meta de 90%.

![Painel Power BI: Visão Executiva](images/powerbi_visao_executiva.png)

> ⚠️ **Dados 100% fictícios**, gerados em Python para fins de portfólio (empresa fictícia "Nexo Indústria S.A."). Nenhum dado real ou confidencial foi utilizado.

---

## 🧭 Contexto e problema de negócio

A Central de Serviços de TI da Nexo Indústria atende as áreas e empresas do grupo (clientes internos) por **4 canais**: Chatbot, E-mail, Teams e Portal Helpdesk. O atendimento é feito por 4 equipes: N1 Atendimento, N2 Sistemas/ERP, N2 Infraestrutura e Acessos.

A meta é resolver **90% dos chamados dentro do prazo (SLA)**, que varia conforme a prioridade:

| Prioridade | Prazo de resolução |
|---|---|
| Crítica | 4 h |
| Alta | 8 h |
| Média | 24 h |
| Baixa | 48 h |

**Pergunta principal:** *onde está o gargalo no atendimento e o que fazer para cumprir o SLA?*

**Perguntas de apoio:**
1. Estamos cumprindo o SLA?
2. Onde está o gargalo (equipe, categoria, canal, horário)?
3. O volume e o backlog estão crescendo?
4. Qual canal funciona melhor?
5. A demora afeta a satisfação do cliente?
6. O que gera retrabalho?

---

## 🛠️ Ferramentas e técnicas

| Ferramenta | Uso no projeto |
|---|---|
| **Python** (pandas, matplotlib, seaborn) | Geração da base fictícia, diagnóstico e tratamento dos dados, modelo estrela e análise exploratória |
| **SQL (PostgreSQL)** + DBeaver | Criação das tabelas com chaves primárias e estrangeiras, carga, conferência e 8 consultas de negócio (JOIN, `HAVING`, CTE, window functions `RANK`, `LAG`, `AVG OVER`) |
| **Power BI** | Conexão ao PostgreSQL, modelagem estrela, tabela calendário, medidas DAX (`CALCULATE`, `DIVIDE`, `DATEADD`), formatação condicional, tema personalizado e navegação por páginas |
| **Git e GitHub** | Versionamento e documentação |

---

## 🗂️ Dados

- **Origem:** base fictícia gerada pelo script [`src/gerar_dados.py`](src/gerar_dados.py), simulando a exportação de um sistema de helpdesk (jan a dez de 2025).
- **Dicionário de dados e fórmulas dos KPIs:** [`docs/dicionario_de_dados.md`](docs/dicionario_de_dados.md)
- **Modelo estrela:** 1 tabela fato (`fato_chamados`) e 7 dimensões (canal, prioridade, categoria, equipe, atendente, cliente e calendário).

### Qualidade dos dados: o que encontrei e como tratei
A base bruta veio com problemas típicos de uma exportação real, inseridos de propósito. O diagnóstico e o tratamento estão no notebook [`notebooks/01_tratamento.ipynb`](notebooks/01_tratamento.ipynb).

| # | Problema | Quantidade | Tratamento |
|---|---|---|---|
| 1 | Linhas duplicadas | 156 | Removidas (13.124 → 12.968 chamados) |
| 2 | Canal escrito de 14 formas diferentes | ~1.000 linhas | Padronizado para 4 canais |
| 3 | Prioridade em branco | 69 | Marcada como "Não informada" |
| 4 | Nota de satisfação fora da escala (0 e 6) | 17 | Transformada em vazio |
| 5 | Nomes de atendentes com espaços e maiúsculas | 28 nomes para 14 pessoas | Padronizados |
| 6 | Datas em dois formatos diferentes | 282 | Conversão aceitando os dois formatos |
| 7 | Chamado "Resolvido" sem data de resolução | 37 | Marcado como inconsistente |
| 8 | Resolução registrada antes da abertura | 32 | Marcado como inconsistente |

> 💡 **Decisão de tratamento:** os chamados inconsistentes **não foram apagados**. Eles continuam contando no volume, mas ficam fora dos cálculos de tempo, para não distorcer os indicadores.

---

## 📈 Indicadores (2025)

| KPI | Resultado |
|---|---|
| **% dentro do SLA** | **87,1%** (meta: 90%) |
| TMA: tempo médio de atendimento | 11,0 h |
| TPR: tempo de primeira resposta | 38,5 min |
| FCR: resolução no primeiro contato | 65,8% |
| CSAT: clientes satisfeitos (notas 4 e 5) | 75,8% |
| Backlog no fim do ano | 73 chamados |

Os valores das medidas DAX foram **validados** com as consultas SQL.

---

## 🔍 Principais descobertas

**1. A meta não foi cumprida.** A central fechou o ano com **87,1%** dos chamados no prazo, **2,9 pontos abaixo** da meta. Foram **1.627 chamados** fora do SLA.

**2. O problema está concentrado no ERP.** A equipe **N2 Sistemas/ERP** tem o pior SLA (**58,6%**) e o maior tempo médio de resolução (**30,8 h**). Já **Acessos** quase não perde prazo (**99,8%**).

**3. Efeito Pareto: 2 de 10 categorias causam 57% dos atrasos.** As duas categorias de ERP concentram **927 dos 1.627** chamados fora do prazo.

![SLA mensal por equipe](images/01_sla_mensal_por_equipe.png)

**4. O ERP despenca entre agosto e outubro.** O SLA da equipe cai de ~70% para **~35%** e se recupera em novembro. Como agosto teve volume normal, o volume sozinho não explica a queda. *Hipótese: implantação de um módulo novo, com chamados mais complexos.*

**5. O problema não é individual.** Os 3 atendentes de ERP têm desempenho muito parecido (SLA entre 57,7% e 59,8%). A causa está no **processo e na relação entre demanda e capacidade** da equipe.

**6. O "efeito sexta-feira".** Chamados abertos na **sexta depois das 14h** estouram o prazo em **61% a 69%** dos casos, contra 4% a 17% nos demais horários. Eles são só **6%** dos chamados, mas respondem por **33% dos estouros**, porque atravessam o fim de semana e o SLA é contado em horas corridas.

![Mapa de calor: dia da semana × hora](images/02_mapa_calor_dia_hora.png)

**7. Cumprir o prazo define a satisfação.** **81,3%** dos clientes atendidos dentro do SLA ficam satisfeitos, contra **39,6%** fora do prazo: a satisfação cai pela metade.

**8. O e-mail é o canal mais lento.** A primeira resposta por e-mail leva em média **1 h 54 min**, cerca de **35 vezes** mais que o Chatbot (3 min).

**9. Retrabalho e insatisfação andam juntos.** Hardware e ERP reabrem **2 a 3 vezes mais** que as outras categorias e têm a menor satisfação.

**10. Chamados esquecidos.** 4 chamados de ERP, abertos entre setembro e outubro, seguiam em aberto no fim do ano, **há 69 a 97 dias**.

O detalhamento completo está em [`docs/descobertas_e_recomendacoes.md`](docs/descobertas_e_recomendacoes.md).

---

## 💡 Recomendações

| # | Recomendação | Impacto estimado* |
|---|---|---|
| 1 | **Revisar o processo da equipe de ERP:** análise de causa raiz, separação entre demandas simples (resolvidas no N1 com base de conhecimento) e complexas, e plano de capacidade para picos previsíveis | ERP a 80% no ano → SLA geral de ~**90,9%** |
| 2 | **Acelerar a primeira resposta do e-mail:** resposta automática, triagem para o Chatbot e o Portal e meta de primeira resposta | Atendimento inicial mais rápido e maior FCR |
| 3 | **Alertar antes de o prazo estourar:** chamados em risco no painel, acompanhamento da idade do backlog e reunião semanal | Proteger o SLA e a satisfação |
| 4 | **Tratar o efeito sexta-feira:** SLA em horas úteis por tipo de serviço (catálogo) **e** plantão ou prioridade na sexta à tarde | Sexta no padrão dos outros dias → SLA de ~**90,8%** |

\* *Simulações feitas com os dados fictícios, não garantias.*

---

## 🖥️ O painel no Power BI

- **Visão Executiva** ✅: KPIs, evolução do SLA × meta, SLA por equipe (semáforo), volume mensal e destaques
- **Análise de Desempenho** 🚧 *(em construção)*: página exploratória com filtros e escolha de métrica
- **Operação e Backlog** 🚧 *(em construção)*: idade do backlog, chamados em risco e detalhamento
- **Segurança por equipe (RLS)** 🚧 *(em construção)*

Arquivo: [`powerbi/service_desk_analytics.pbix`](powerbi/service_desk_analytics.pbix)

---

## ▶️ Como reproduzir

1. Instale as bibliotecas: `pip install -r requirements.txt`
2. Gere a base bruta: `python src/gerar_dados.py`
3. Rode o notebook [`notebooks/01_tratamento.ipynb`](notebooks/01_tratamento.ipynb) para criar o modelo estrela em `data/processed/`
4. No PostgreSQL, rode [`sql/00_criar_tabelas.sql`](sql/00_criar_tabelas.sql), importe os CSVs de `data/processed/` e rode os scripts de `sql/01` em diante, na ordem
5. Rode o notebook [`notebooks/02_analise_exploratoria.ipynb`](notebooks/02_analise_exploratoria.ipynb)
6. Abra o painel `powerbi/service_desk_analytics.pbix` no Power BI Desktop

---

## 📁 Estrutura do repositório

```
service-desk-analytics/
├── data/
│   ├── raw/            # base bruta (com erros de propósito)
│   └── processed/      # modelo estrela tratado
├── docs/               # dicionário de dados, descobertas e recomendações
├── images/             # gráficos e prints do painel
├── notebooks/          # tratamento e análise exploratória (Python)
├── powerbi/            # painel .pbix e tema
├── sql/                # criação, carga e consultas de negócio (PostgreSQL)
└── src/                # scripts Python (geração de dados e do fundo do painel)
```

---

## ⚖️ Limitações

- Os dados são **fictícios**: os padrões foram criados para simular situações comuns em uma central de atendimento.
- O SLA foi calculado em **horas corridas**, sem descontar noites e fins de semana (é justamente o que explica o efeito sexta-feira).
- As hipóteses de causa (como a implantação de um módulo de ERP) precisariam ser confirmadas com a área em um caso real.

---

## 👩‍💻 Autora

**Victoria Macedo**: Análise de Dados, Business Intelligence e Análise de Negócios
Experiência em atendimento a clientes internos de TI, indicadores de atendimento e melhoria contínua.

[LinkedIn](https://www.linkedin.com/in/victoriakemelly/)
