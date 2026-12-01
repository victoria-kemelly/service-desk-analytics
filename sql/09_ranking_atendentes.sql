-- 09_ranking_atendentes.sql
-- Pergunta: como cada atendente se compara aos colegas da mesma equipe?
SET search_path TO service_desk;

-- Etapa 1: desempenho de cada atendente
WITH desempenho AS (
    SELECT
        e.equipe,
        a.atendente,
        COUNT(*)                         AS chamados,
        ROUND(AVG(f.horas_resolucao), 1) AS tma_horas,
        ROUND(100.0 * COUNT(*) FILTER (WHERE f.dentro_sla = 'Sim')
              / COUNT(f.dentro_sla), 1)  AS pct_sla
    FROM fato_chamados AS f
    JOIN dim_atendente AS a ON a.id_atendente = f.id_atendente
    JOIN dim_equipe    AS e ON e.id_equipe    = f.id_equipe
    WHERE f.status = 'Resolvido'
      AND f.flag_inconsistente = 'Não'
    GROUP BY e.equipe, a.atendente
)
-- Etapa 2: ranking e comparação com a média da equipe
SELECT
    equipe,
    atendente,
    chamados,
    tma_horas,
    pct_sla,
    RANK() OVER (PARTITION BY equipe ORDER BY pct_sla DESC)       AS ranking_na_equipe,
    ROUND(pct_sla - AVG(pct_sla) OVER (PARTITION BY equipe), 1)   AS diferenca_media_equipe
FROM desempenho
ORDER BY equipe, ranking_na_equipe;
