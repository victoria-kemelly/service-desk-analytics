"""
gerar_dados.py
---------------
Gera uma base FICTÍCIA de chamados de uma Central de Serviços de TI
(empresa fictícia "Nexo Indústria S.A."), simulando a exportação de um
sistema de helpdesk.

Nenhum dado real é usado. Os padrões foram inspirados em uma rotina comum
de service desk (chatbot, e-mail, Teams e portal).

A base sai "bruta", com erros de propósito (duplicatas, textos
inconsistentes, datas em formatos diferentes etc.) para praticar o
tratamento de dados na Etapa 3.

Como rodar:
    python src/gerar_dados.py
Saída:
    data/raw/export_helpdesk_2025.csv
"""

from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42  # semente: garante que os dados saiam iguais toda vez
rng = np.random.default_rng(SEED)

PASTA_SAIDA = Path(__file__).resolve().parents[1] / "data" / "raw"
PASTA_SAIDA.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. Cadastros (vão virar as dimensões do modelo estrela)
# ---------------------------------------------------------------------------
CANAIS = {"Chatbot": 0.40, "E-mail": 0.22, "Teams": 0.18, "Portal Helpdesk": 0.20}

# prazo de resolução (SLA) em horas corridas
PRIORIDADES = {
    "Crítica": (0.05, 4),
    "Alta": (0.15, 8),
    "Média": (0.50, 24),
    "Baixa": (0.30, 48),
}

# categoria: (peso, equipe responsável, mediana de resolução em horas, chance de escalonar)
CATEGORIAS = {
    "Senha e desbloqueio":        (0.20, "Acessos",           0.4, 0.02),
    "Acesso a sistemas":          (0.12, "Acessos",           3.0, 0.10),
    "ERP - Pedidos de compra":    (0.10, "N2 Sistemas/ERP",  10.0, 0.85),
    "ERP - Pagamentos e custos":  (0.08, "N2 Sistemas/ERP",  12.0, 0.85),
    "E-mail e Teams":             (0.12, "N1 Atendimento",    1.5, 0.10),
    "Hardware e equipamentos":    (0.08, "N2 Infraestrutura", 10.0, 0.70),
    "Rede e VPN":                 (0.07, "N2 Infraestrutura",  6.0, 0.60),
    "Impressoras":                (0.07, "N1 Atendimento",    2.5, 0.15),
    "Instalação de software":     (0.08, "N1 Atendimento",    4.0, 0.20),
    "Dúvidas gerais":             (0.08, "N1 Atendimento",    0.8, 0.05),
}

ATENDENTES = {
    "N1 Atendimento": ["Ana Ribeiro", "Bruno Lima", "Carla Souza",
                       "Diego Alves", "Elisa Rocha", "Felipe Nunes"],
    "N2 Sistemas/ERP": ["Gabriela Melo", "Henrique Dias", "Isabela Cruz"],
    "N2 Infraestrutura": ["João Pires", "Karina Lopes", "Lucas Barros"],
    "Acessos": ["Marina Costa", "Nicolas Prado"],
}

EMPRESAS = {"Nexo Baterias": 0.45, "Nexo Logística": 0.20,
            "Nexo Plásticos": 0.20, "Nexo Corporativo": 0.15}
AREAS = {"Produção": 0.22, "Financeiro": 0.14, "Compras": 0.13, "Comercial": 0.12,
         "Logística": 0.12, "RH": 0.09, "Qualidade": 0.08, "Manutenção": 0.10}

# ---------------------------------------------------------------------------
# 2. Datas de abertura (jan a dez/2025)
# ---------------------------------------------------------------------------
dias = pd.date_range("2025-01-01", "2025-12-31", freq="D")
# volume extra em meses de fechamento/implantação (histórias para descobrir)
efeito_mes = {1: 1.10, 2: 1.00, 3: 1.05, 4: 0.95, 5: 0.95, 6: 1.00,
              7: 1.05, 8: 1.15, 9: 1.25, 10: 1.20, 11: 1.00, 12: 0.85}
efeito_dia_semana = {0: 1.30, 1: 1.05, 2: 1.00, 3: 0.95, 4: 0.85, 5: 0.06, 6: 0.03}

aberturas = []
for dia in dias:
    media = 46 * efeito_mes[dia.month] * efeito_dia_semana[dia.weekday()]
    qtd = rng.poisson(media)
    # horário: picos às 8h-10h e 13h-15h
    horas = rng.choice(
        np.arange(7, 19), size=qtd,
        p=np.array([3, 12, 14, 11, 8, 5, 10, 11, 9, 7, 6, 4]) / 100,
    )
    minutos = rng.integers(0, 60, size=qtd)
    for h, m in zip(horas, minutos):
        aberturas.append(dia + pd.Timedelta(hours=int(h), minutes=int(m)))

aberturas = sorted(aberturas)
n = len(aberturas)

# ---------------------------------------------------------------------------
# 3. Sorteio dos atributos de cada chamado
# ---------------------------------------------------------------------------
def sortear(dicionario, tamanho):
    chaves = list(dicionario)
    pesos = np.array([v if not isinstance(v, tuple) else v[0] for v in dicionario.values()])
    return rng.choice(chaves, size=tamanho, p=pesos / pesos.sum())

df = pd.DataFrame({"data_abertura": aberturas})
df["categoria"] = sortear(CATEGORIAS, n)
df["prioridade"] = sortear(PRIORIDADES, n)
df["empresa"] = sortear(EMPRESAS, n)
df["area_solicitante"] = sortear(AREAS, n)

# canal depende um pouco da categoria (senha costuma ir pelo chatbot; ERP por e-mail)
canais = []
for cat in df["categoria"]:
    pesos = dict(CANAIS)
    if cat == "Senha e desbloqueio":
        pesos.update({"Chatbot": 0.75, "E-mail": 0.05, "Teams": 0.10, "Portal Helpdesk": 0.10})
    elif cat.startswith("ERP"):
        pesos.update({"Chatbot": 0.15, "E-mail": 0.45, "Teams": 0.15, "Portal Helpdesk": 0.25})
    canais.append(rng.choice(list(pesos), p=np.array(list(pesos.values())) / sum(pesos.values())))
df["canal"] = canais

df["equipe"] = df["categoria"].map(lambda c: CATEGORIAS[c][1])
df["atendente"] = df["equipe"].map(lambda e: rng.choice(ATENDENTES[e]))

# ---------------------------------------------------------------------------
# 4. Tempos: primeira resposta e resolução
# ---------------------------------------------------------------------------
# primeira resposta (minutos): e-mail é o canal mais lento
tpr_base = {"Chatbot": 3, "Teams": 12, "Portal Helpdesk": 35, "E-mail": 95}
fator_prior = {"Crítica": 0.3, "Alta": 0.6, "Média": 1.0, "Baixa": 1.4}
tpr_min = [
    rng.lognormal(np.log(tpr_base[c] * fator_prior[p]), 0.6)
    for c, p in zip(df["canal"], df["prioridade"])
]
df["data_primeira_resposta"] = df["data_abertura"] + pd.to_timedelta(tpr_min, unit="m")

# resolução (horas)
fator_prior_res = {"Crítica": 0.35, "Alta": 0.6, "Média": 1.0, "Baixa": 1.3}
res_h = []
escalonado = []
for _, r in df.iterrows():
    _, equipe, mediana, p_esc = CATEGORIAS[r["categoria"]]
    esc = rng.random() < p_esc
    h = rng.lognormal(np.log(mediana * fator_prior_res[r["prioridade"]]), 0.75)
    # GARGALO 1: N2 Sistemas/ERP sobrecarregado de ago a out (implantação de módulo novo)
    if equipe == "N2 Sistemas/ERP" and r["data_abertura"].month in (8, 9, 10):
        h *= 2.1
    # GARGALO 2: chamados abertos na sexta à tarde atravessam o fim de semana
    if r["data_abertura"].weekday() == 4 and r["data_abertura"].hour >= 14 and equipe != "Acessos":
        h += rng.uniform(40, 64)
    if esc:
        h *= 1.4
    res_h.append(h)
    escalonado.append(esc)

df["escalonado"] = escalonado
df["data_resolucao"] = df["data_abertura"] + pd.to_timedelta(res_h, unit="h")

# reabertura: mais comum em ERP e hardware
p_reab = df["categoria"].map(lambda c: 0.12 if c.startswith("ERP") or c.startswith("Hardware") else 0.04)
df["reaberto"] = rng.random(n) < p_reab

# status: chamados cuja resolução passaria de 31/12 ficam em aberto (backlog); 1% cancelados
fim = pd.Timestamp("2025-12-31 23:59")
df["status"] = np.where(df["data_resolucao"] > fim, "Em aberto", "Resolvido")
cancelar = (rng.random(n) < 0.01) & (df["status"] == "Resolvido")
df.loc[cancelar, "status"] = "Cancelado"
# backlog: parte dos chamados de N2 abertos na 2ª quinzena de dezembro segue sem solução,
# e alguns chamados antigos de ERP ficaram "esquecidos" na fila desde set/out
n2 = df["equipe"].str.startswith("N2")
dez = df["data_abertura"] >= "2025-12-15"
df.loc[n2 & dez & (rng.random(n) < 0.35), "status"] = "Em aberto"
erp_antigo = (df["equipe"] == "N2 Sistemas/ERP") & df["data_abertura"].dt.month.isin([9, 10])
df.loc[erp_antigo & (rng.random(n) < 0.02), "status"] = "Em aberto"
df.loc[df["status"] != "Resolvido", "data_resolucao"] = pd.NaT

# ---------------------------------------------------------------------------
# 5. Satisfação (CSAT, nota de 1 a 5) — cerca de 35% respondem
# ---------------------------------------------------------------------------
prazo = df["prioridade"].map(lambda p: PRIORIDADES[p][1])
horas_resol = (df["data_resolucao"] - df["data_abertura"]).dt.total_seconds() / 3600
dentro_sla = horas_resol <= prazo
notas = []
for ok, reab, status in zip(dentro_sla, df["reaberto"], df["status"]):
    if status != "Resolvido" or rng.random() > 0.35:
        notas.append(np.nan)
        continue
    base = [0.02, 0.03, 0.10, 0.35, 0.50] if ok else [0.12, 0.18, 0.30, 0.25, 0.15]
    if reab:
        base = [0.20, 0.25, 0.30, 0.15, 0.10]
    notas.append(rng.choice([1, 2, 3, 4, 5], p=base))
df["nota_satisfacao"] = notas

# ---------------------------------------------------------------------------
# 6. Montar a exportação no formato de um sistema de helpdesk
# ---------------------------------------------------------------------------
df.insert(0, "numero_chamado", [f"CH{2025000000 + i + 1}" for i in range(n)])
df["escalonado"] = df["escalonado"].map({True: "Sim", False: "Não"})
df["reaberto"] = df["reaberto"].map({True: "Sim", False: "Não"})

colunas = ["numero_chamado", "data_abertura", "data_primeira_resposta", "data_resolucao",
           "status", "canal", "prioridade", "categoria", "equipe", "atendente",
           "empresa", "area_solicitante", "escalonado", "reaberto", "nota_satisfacao"]
bruto = df[colunas].copy()

def fmt(serie):
    return serie.dt.strftime("%d/%m/%Y %H:%M").fillna("")

for col in ["data_abertura", "data_primeira_resposta", "data_resolucao"]:
    bruto[col] = fmt(bruto[col])
bruto["nota_satisfacao"] = bruto["nota_satisfacao"].map(lambda x: "" if pd.isna(x) else str(int(x)))

# ---------------------------------------------------------------------------
# 7. ERROS DE PROPÓSITO (para tratar na Etapa 3)
# ---------------------------------------------------------------------------
def amostra(frac):
    return rng.random(len(bruto)) < frac

# 7.1 canal escrito de jeitos diferentes
variacoes = {"Chatbot": ["chatbot", "Chat bot", "CHATBOT"],
             "E-mail": ["email", "Email", "E-MAIL "],
             "Teams": ["teams", " Teams"],
             "Portal Helpdesk": ["Portal", "portal helpdesk"]}
m = amostra(0.08)
bruto.loc[m, "canal"] = bruto.loc[m, "canal"].map(lambda c: rng.choice(variacoes[c]))

# 7.2 nomes de atendentes com espaços sobrando ou em maiúsculas
m = amostra(0.04)
bruto.loc[m, "atendente"] = bruto.loc[m, "atendente"].map(lambda a: f"  {a.upper()} ")

# 7.3 datas em outro formato (aaaa-mm-dd)
m = amostra(0.02)
bruto.loc[m, "data_abertura"] = pd.to_datetime(
    bruto.loc[m, "data_abertura"], format="%d/%m/%Y %H:%M").dt.strftime("%Y-%m-%d %H:%M:%S")

# 7.4 prioridade em branco
bruto.loc[amostra(0.005), "prioridade"] = ""

# 7.5 nota de satisfação fora da escala (0 ou 6)
m = amostra(0.003) & (bruto["nota_satisfacao"] != "")
bruto.loc[m, "nota_satisfacao"] = rng.choice(["0", "6"], size=m.sum())

# 7.6 data de resolução ANTES da abertura (erro de digitação)
m = amostra(0.003) & (bruto["status"] == "Resolvido") & ~bruto["data_abertura"].str.contains("-")
abert = pd.to_datetime(bruto.loc[m, "data_abertura"], format="%d/%m/%Y %H:%M")
bruto.loc[m, "data_resolucao"] = (abert - pd.Timedelta(days=1)).dt.strftime("%d/%m/%Y %H:%M")

# 7.7 status "Resolvido" sem data de resolução
m = amostra(0.003) & (bruto["status"] == "Resolvido")
bruto.loc[m, "data_resolucao"] = ""

# 7.8 linhas duplicadas (exportação repetida)
dup = bruto.sample(frac=0.012, random_state=SEED)
bruto = pd.concat([bruto, dup]).sort_values("numero_chamado").reset_index(drop=True)

# ---------------------------------------------------------------------------
# 8. Salvar (padrão brasileiro: separador ";" e UTF-8 com BOM para abrir no Excel)
# ---------------------------------------------------------------------------
arquivo = PASTA_SAIDA / "export_helpdesk_2025.csv"
bruto.to_csv(arquivo, sep=";", index=False, encoding="utf-8-sig")
print(f"Arquivo gerado: {arquivo}  |  {len(bruto):,} linhas".replace(",", "."))
