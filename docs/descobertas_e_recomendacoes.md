# Descobertas e recomendações

> ⚠️ Dados 100% fictícios, criados para fins de portfólio (empresa fictícia "Nexo Indústria S.A.").
> As estimativas de impacto são simulações feitas com esses dados, não garantias.


**Pergunta principal:** onde está o gargalo no atendimento e o que fazer para cumprir o SLA?

---

## Principais descobertas

| # | Descoberta | Consulta |
|---|---|---|
| 1 | A central fechou 2025 com **87,1%** dos chamados no prazo, **2,9 pontos abaixo** da meta de 90%. São **1.627 chamados** fora do SLA. | `sql/03_visao_geral.sql` |
| 2 | A equipe **N2 Sistemas/ERP** tem o pior SLA (**58,6%**) e o maior tempo médio de resolução (**30,8 h**), enquanto **Acessos** quase não perde prazo (**99,8%**). O problema está concentrado, não espalhado pela central. | `sql/04_sla_por_equipe.sql` |
| 3 | O SLA do ERP **cai pela metade entre agosto e outubro** (de ~70% para ~35%) e se recupera em novembro. As outras equipes não tiveram a mesma queda. *Hipótese: implantação de um módulo novo, que gerou mais chamados e mais complexos para a mesma equipe.* | `sql/05_sla_por_mes.sql` |
| 4 | O **e-mail** é o canal mais lento para a primeira resposta (**1 h 54 min** em média, cerca de **35 vezes** mais que o Chatbot) e tem a menor resolução no 1º contato (**52,4%**, contra **76,1%** do Chatbot). | `sql/06_desempenho_por_canal.sql` |
| 5 | Apenas **2 das 10 categorias** (as de ERP) concentram **57%** dos chamados fora do prazo (**927 de 1.627**), um típico efeito de Pareto. | `sql/07_gargalo_por_categoria.sql` |
| 6 | Cumprir o prazo é decisivo para a satisfação: **81,3%** dos clientes atendidos dentro do SLA ficam satisfeitos, contra **39,6%** fora dele (**41,7 pontos** de diferença). A nota média cai de **4,17** para **3,14**. | `sql/08_csat_vs_sla.sql` |
| 7 | Na equipe de ERP, os 3 atendentes têm desempenho **muito parecido** (SLA de 57,7% a 59,8%, tempo médio de 30 a 32 h, de 730 a 768 chamados cada). O problema **não é individual**: está no **processo e na relação entre demanda e capacidade** da equipe. | `sql/09_ranking_atendentes.sql` |
| 8 | **Setembro (1.320) e outubro (1.275)** foram os meses com mais chamados abertos, coincidindo com a queda do SLA do ERP. Porém, em **agosto** o volume foi normal (1.086) e o SLA do ERP já tinha caído, então o **volume sozinho não explica** a queda: a **complexidade** dos chamados também pesou. Em **dezembro**, o saldo entre abertos e resolvidos foi o maior do ano (**+74**), deixando um backlog para janeiro. | `sql/10_evolucao_mensal.sql` |
| 9 | Chamados abertos na **sexta-feira depois das 14h** ficam fora do prazo em **61% a 69%** dos casos, contra 4% a 17% nos demais horários. Eles são só **6%** dos chamados, mas respondem por **33%** de todos os estouros de SLA (536 de 1.627), porque atravessam o fim de semana e o SLA é contado em horas corridas. | `notebooks/02_analise_exploratoria.ipynb` |
| 10 | **Hardware (12,5%)**, **ERP - Pagamentos (11,5%)** e **ERP - Pedidos (10,5%)** reabrem **2 a 3 vezes mais** que as demais categorias (3% a 5%) e têm a menor satisfação (CSAT de 58% a 67%, contra 77% a 83% nas outras). Retrabalho e insatisfação andam juntos. | `notebooks/02_analise_exploratoria.ipynb` |
| 11 | Dos **73 chamados em aberto** em 31/12/2025, **4 têm mais de 30 dias** (de 69 a 97 dias). Todos são de **ERP** e foram abertos entre **25/09 e 23/10**, no pico de problemas da equipe: chamados "esquecidos" no backlog. | `notebooks/02_analise_exploratoria.ipynb` |

---

## Recomendações

### 1. Reforçar a equipe de ERP nos períodos de pico
- **Problema:** o ERP concentra 57% dos atrasos, e o SLA da equipe cai para ~35% entre agosto e outubro.
- **Ação:** revisar o processo da equipe com **análise de causa raiz** dos chamados de ERP, separando as demandas simples (que poderiam ser resolvidas no N1, com base de conhecimento e treinamento) das realmente complexas; avaliar a **capacidade da equipe versus a demanda** e criar um plano para picos previsíveis (implantações e fechamentos), com reforço temporário ou plantão.
- **Impacto estimado:** se o ERP mantivesse em ago–out o seu desempenho normal (68,4%), o SLA geral subiria para ~**88,9%**. Se o ERP chegasse a **80%** no ano todo, o SLA geral iria para ~**90,9%**, cumprindo a meta.

### 2. Acelerar a primeira resposta do e-mail
- **Problema:** primeira resposta de 1 h 54 min (35x o Chatbot) e FCR de 52,4%.
- **Ação:** resposta automática com número e prazo do chamado; triagem que direcione demandas simples (senha, dúvidas, acesso) para o Chatbot ou o Portal; meta de primeira resposta para o e-mail (ex.: até 30 min).
- **Impacto esperado:** atendimento inicial mais rápido e maior resolução no 1º contato.

### 3. Alertar antes de o prazo estourar e acompanhar o backlog antigo
- **Problema:** cumprir o prazo é o que mais pesa na satisfação: 81,3% de clientes satisfeitos dentro do SLA contra 39,6% fora dele.
- **Ação:** alerta no painel de chamados em risco (ex.: 80% do prazo consumido), indicador de **idade do backlog** (aging) para que nenhum chamado fique esquecido e reunião semanal rápida sobre chamados em risco e backlog.
- **Impacto esperado:** agir antes do estouro, protegendo o SLA e a satisfação.

### 4. Tratar o "efeito sexta-feira" na regra e na operação
- **Problema:** chamados abertos na sexta após as 14h respondem por 33% dos estouros de SLA, porque o fim de semana entra na contagem.
- **Ação (regra):** revisar o SLA para contar **horas úteis** e definir prazos por tipo de serviço no **catálogo de serviços**, de acordo com a complexidade de cada um. Assim o indicador fica justo com a equipe.
- **Ação (operação):** criar um **plantão ou uma regra de prioridade na sexta à tarde** para os chamados críticos e de alta prioridade, para que o cliente não espere o fim de semana inteiro.
- **Impacto estimado:** se esses chamados tivessem o mesmo desempenho dos outros dias (~9% fora do prazo), o SLA geral subiria de 87,1% para ~**90,8%**, batendo a meta.
- **Cuidado:** mudar só a regra melhora o número, mas não a experiência do cliente. Por isso as duas ações devem andar juntas.