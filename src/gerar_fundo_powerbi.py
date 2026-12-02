"""
gerar_fundo_powerbi.py
----------------------
Gera as imagens de fundo (1920 x 1080, proporção 16:9) das páginas do painel
de Service Desk no Power BI: fundo cinza-claro, menu lateral escuro e cartões
brancos arredondados, com ícones nos KPIs.

Os gráficos e cartões do Power BI ficam POR CIMA, com fundo transparente.

Como rodar:
    python src/gerar_fundo_powerbi.py
Saída:
    images/fundo_powerbi_1_visao_executiva.png
    images/fundo_powerbi_2_analise.png
    images/fundo_powerbi_3_operacao.png
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 1.5                    # escala: 1.5 = 1920 x 1080 (tamanho recomendado para fundos no Power BI)
W, H = 1280, 720           # tamanho da página no Power BI

FONTES = Path("/usr/share/fonts/truetype/google-fonts/ofl/firasans")
PASTA = Path(__file__).resolve().parents[1] / "images"
PASTA.mkdir(exist_ok=True)

# Paleta
FUNDO = "#F4F5F7"
MENU = "#1C1C1E"
CARTAO = "#FFFFFF"
BORDA = "#E5E7EB"
GRAFITE = "#1C1C1E"
CINZA = "#6B7280"
CINZA_MENU = "#9CA3AF"
AMBAR = "#F59E0B"
AMBAR_CLARO = "#FEF3C7"
ATIVO_MENU = "#2C2C2E"


def fonte(peso, tamanho):
    return ImageFont.truetype(str(FONTES / f"FiraSans-{peso}.ttf"), round(tamanho * S))


def p(*valores):
    """Converte coordenadas da página (1280x720) para a imagem 2x."""
    return [v * S for v in valores]


def cartao(d, x0, y0, x1, y1, cor=CARTAO, borda=BORDA, raio=14):
    d.rounded_rectangle(p(x0, y0, x1, y1), radius=raio * S, fill=cor,
                        outline=borda, width=max(1, round(S)))


# ---------------------------------------------------------------- ícones
def icone_alvo(d, cx, cy, cor):
    for r in (9, 5.5, 2):
        d.ellipse(p(cx - r, cy - r, cx + r, cy + r), outline=cor, width=int(1.6 * S))
    d.ellipse(p(cx - 1.5, cy - 1.5, cx + 1.5, cy + 1.5), fill=cor)


def icone_relogio(d, cx, cy, cor):
    d.ellipse(p(cx - 9, cy - 9, cx + 9, cy + 9), outline=cor, width=int(1.8 * S))
    d.line(p(cx, cy, cx, cy - 5.5), fill=cor, width=int(1.8 * S))
    d.line(p(cx, cy, cx + 4.5, cy + 2.5), fill=cor, width=int(1.8 * S))


def icone_balao(d, cx, cy, cor):
    d.rounded_rectangle(p(cx - 9, cy - 7.5, cx + 9, cy + 5), radius=4 * S,
                        outline=cor, width=int(1.8 * S))
    d.polygon(p(cx - 5, cy + 4, cx - 5, cy + 9.5, cx + 1, cy + 4), fill=cor)
    for dx in (-4, 0, 4):
        d.ellipse(p(cx + dx - 1.2, cy - 2.5, cx + dx + 1.2, cy - 0.1), fill=cor)


def icone_check(d, cx, cy, cor):
    d.ellipse(p(cx - 9, cy - 9, cx + 9, cy + 9), outline=cor, width=int(1.8 * S))
    d.line(p(cx - 4.5, cy + 0.5, cx - 1, cy + 4, cx + 5, cy - 3.5), fill=cor,
           width=int(2 * S), joint="curve")


def icone_estrela(d, cx, cy, cor):
    pontos = []
    for i in range(10):
        ang = math.pi / 2 + i * math.pi / 5
        r = 9.5 if i % 2 == 0 else 4
        pontos += [cx + r * math.cos(ang), cy - r * math.sin(ang)]
    d.polygon(p(*pontos), outline=cor, width=int(1.6 * S))


def icone_fila(d, cx, cy, cor):
    for dy in (-6, 0, 6):
        d.rounded_rectangle(p(cx - 9, cy + dy - 1.6, cx + 9, cy + dy + 1.6),
                            radius=1.5 * S, fill=cor)


def icone_grade(d, cx, cy, cor):
    for dx in (-5, 5):
        for dy in (-5, 5):
            d.rounded_rectangle(p(cx + dx - 3.8, cy + dy - 3.8, cx + dx + 3.8, cy + dy + 3.8),
                                radius=1.5 * S, outline=cor, width=int(1.5 * S))


def icone_barras(d, cx, cy, cor):
    for dx, alt in ((-6, 6), (0, 11), (6, 8)):
        d.rounded_rectangle(p(cx + dx - 2, cy + 7 - alt, cx + dx + 2, cy + 7),
                            radius=1 * S, fill=cor)


# ---------------------------------------------------------------- layout
MENU_LARGURA = 200
X0, X1 = 220, 1260                  # área de conteúdo
KPI_Y0, KPI_Y1 = 96, 186
LINHA2 = (200, 445)
LINHA3 = (457, 690)
MEIO = 735                          # divisão entre os cartões da esquerda e da direita

PAGINAS = [
    ("Visão Executiva", icone_grade),
    ("Análise de Desempenho", icone_barras),
    ("Operação e Backlog", icone_fila),
]

KPIS = [icone_alvo, icone_relogio, icone_balao, icone_check, icone_estrela, icone_fila]


def desenhar(pagina_ativa, nome_arquivo, com_kpis=True, menu_detalhado=False,
             linhas=(LINHA2, LINHA3), meio=MEIO, kpis=KPIS, linhas_inteiras=()):
    img = Image.new("RGB", (round(W * S), round(H * S)), FUNDO)
    d = ImageDraw.Draw(img)

    # ---- menu lateral
    d.rectangle(p(0, 0, MENU_LARGURA, H), fill=MENU)
    # Detalhes do menu (logo, botões, rodapé): na versão final eles são montados
    # direto no Power BI (formas, caixas de texto e navegador de páginas), que fica mais nítido.
    if menu_detalhado:
        d.rounded_rectangle(p(20, 24, 52, 56), radius=8 * S, fill=AMBAR)
        d.text(p(36, 40), "SD", font=fonte("Bold", 13), fill=GRAFITE, anchor="mm")
        d.text(p(62, 30), "Service Desk", font=fonte("SemiBold", 14), fill="#FFFFFF")
        d.text(p(62, 48), "Analytics", font=fonte("Regular", 11), fill=CINZA_MENU)

        d.text(p(20, 96), "PAINÉIS", font=fonte("Medium", 9), fill=CINZA)
        for i, (nome, icone) in enumerate(PAGINAS):
            y = 116 + i * 44
            ativo = i == pagina_ativa
            if ativo:
                d.rounded_rectangle(p(12, y, MENU_LARGURA - 12, y + 36), radius=8 * S, fill=AMBAR)
            cor = GRAFITE if ativo else CINZA_MENU
            icone(d, 34, y + 18, cor)
            d.text(p(52, y + 18), nome, font=fonte("Medium" if ativo else "Regular", 12),
                   fill=cor, anchor="lm")

        # rodapé do menu
        d.rounded_rectangle(p(12, 612, MENU_LARGURA - 12, 700), radius=10 * S, fill=ATIVO_MENU)
        d.text(p(24, 628), "Projeto de portfólio", font=fonte("SemiBold", 11), fill="#FFFFFF")
        d.text(p(24, 648), "Dados fictícios.", font=fonte("Regular", 10), fill=CINZA_MENU)
        d.text(p(24, 664), "Python · PostgreSQL ·", font=fonte("Regular", 10), fill=CINZA_MENU)
        d.text(p(24, 680), "Power BI", font=fonte("Regular", 10), fill=CINZA_MENU)


    # ---- cartões dos KPIs
    if com_kpis:
        n = len(kpis)
        largura = (X1 - X0 - (n - 1) * 12) / n
        for i, icone in enumerate(kpis):
            x0 = X0 + i * (largura + 12)
            x1 = x0 + largura
            destaque = i == 0
            cartao(d, x0, KPI_Y0, x1, KPI_Y1,
                   cor=GRAFITE if destaque else CARTAO,
                   borda=GRAFITE if destaque else BORDA)
            # ícone no canto superior direito
            cx, cy = x1 - 26, KPI_Y0 + 26
            d.rounded_rectangle(p(cx - 15, cy - 15, cx + 15, cy + 15), radius=8 * S,
                                fill=ATIVO_MENU if destaque else AMBAR_CLARO)
            icone(d, cx, cy, AMBAR if destaque else "#B45309")

    # ---- cartões dos gráficos (2 x 2)
    for (y0, y1) in linhas:
        if (y0, y1) in linhas_inteiras:      # cartão único, de ponta a ponta
            cartao(d, X0, y0, X1, y1)
        else:
            cartao(d, X0, y0, meio - 6, y1)
            cartao(d, meio + 6, y0, X1, y1)

    # ---- rodapé
    d.text(p(X1, 706), "Dados fictícios para fins de portfólio · Fonte: PostgreSQL (modelo estrela)",
           font=fonte("Regular", 9), fill=CINZA, anchor="rm")

    img.save(PASTA / nome_arquivo, optimize=True)
    print("Imagem gerada:", PASTA / nome_arquivo)


# Fundo único para todas as páginas: o menu é montado no Power BI
desenhar(None, "fundo_powerbi.png")

# Página "Análise de Desempenho": sem os cartões de KPI e com a grade 2 x 2 mais alta
# (o seletor de métrica fica entre o título e a grade)
desenhar(None, "fundo_powerbi_analise.png", com_kpis=False,
         linhas=((120, 405), (417, 690)), meio=792)

# Página "Operação e Backlog": 4 KPIs, 2 gráficos lado a lado e uma tabela larga embaixo
desenhar(None, "fundo_powerbi_operacao.png",
         kpis=[icone_fila, icone_relogio, icone_alvo, icone_check],
         linhas=((200, 420), (432, 690)), linhas_inteiras=((432, 690),))
