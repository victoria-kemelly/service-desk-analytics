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

---

## Recomendações

### 1. Reforçar a equipe de ERP nos períodos de pico
- **Problema:** o ERP concentra 57% dos atrasos, e o SLA da equipe cai para ~35% entre agosto e outubro.
- **Ação:** plano de capacidade para picos previsíveis (implantações e fechamentos), com reforço temporário ou plantão; base de conhecimento e treinamento do N1 para resolver dúvidas simples de pedidos e pagamentos sem escalar.
- **Impacto estimado:** se o ERP mantivesse em ago–out o seu desempenho normal (68,4%), o SLA geral subiria para ~**88,9%**. Se o ERP chegasse a **80%** no ano todo, o SLA geral iria para ~**90,9%**, cumprindo a meta.

### 2. Acelerar a primeira resposta do e-mail
- **Problema:** primeira resposta de 1 h 54 min (35x o Chatbot) e FCR de 52,4%.
- **Ação:** resposta automática com número e prazo do chamado; triagem que direcione demandas simples (senha, dúvidas, acesso) para o Chatbot ou o Portal; meta de primeira resposta para o e-mail (ex.: até 30 min).
- **Impacto esperado:** atendimento inicial mais rápido e maior resolução no 1º contato.

### 3. Alertar antes de o prazo estourar
- **Problema:** cumprir o prazo é o que mais pesa na satisfação (a confirmar na consulta de CSAT × SLA).
- **Ação:** alerta no painel de chamados em risco (ex.: 80% do prazo consumido) e reunião semanal rápida sobre chamados em risco e backlog.
- **Impacto esperado:** agir antes do estouro, protegendo o SLA e a satisfação.
