-- 10_evolucao_mensal.sql
-- Pergunta: como evoluem as entradas e saídas de chamados mês a mês?
SET search_path TO service_desk;

-- Etapa 1: quantos chamados ENTRARAM em cada mês
WITH entradas AS (
    SELECT
        DATE_TRUNC('month', data_abertura)::date AS mes,
        COUNT(*)                                 AS abertos
    FROM fato_chamados
    GROUP BY 1
),

-- Etapa 2: quantos chamados foram RESOLVIDOS em cada mês
saidas AS (
    SELECT
        DATE_TRUNC('month', data_resolucao)::date AS mes,
        COUNT(*)                                  AS resolvidos
    FROM fato_chamados
    WHERE status = 'Resolvido'
      AND data_resolucao IS NOT NULL
    GROUP BY 1
)

-- Etapa 3: junta as duas tabelas e calcula o saldo e a variação
SELECT
    TO_CHAR(e.mes, 'YYYY-MM')                        AS mes,
    e.abertos,
    COALESCE(s.resolvidos, 0)                        AS resolvidos,
    e.abertos - COALESCE(s.resolvidos, 0)            AS saldo_do_mes,
    e.abertos - LAG(e.abertos) OVER (ORDER BY e.mes) AS variacao_abertos,
    ROUND(100.0 * (e.abertos - LAG(e.abertos) OVER (ORDER BY e.mes))
          / LAG(e.abertos) OVER (ORDER BY e.mes), 1)  AS variacao_pct
FROM entradas  AS e
LEFT JOIN saidas AS s ON s.mes = e.mes
ORDER BY e.mes;
