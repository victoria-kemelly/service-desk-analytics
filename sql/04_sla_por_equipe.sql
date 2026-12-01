-- 04_sla_por_equipe.sql
-- Pergunta: qual equipe tem o pior desempenho no SLA?
SET search_path TO service_desk;

SELECT
    e.equipe,
    COUNT(*) AS chamados,
    ROUND(100.0 * COUNT(*) FILTER (WHERE f.dentro_sla = 'Sim') / COUNT(f.dentro_sla), 1) AS pct_sla,
    ROUND(AVG(f.horas_resolucao) FILTER (WHERE f.status = 'Resolvido'
                                         AND f.flag_inconsistente = 'Não'), 1) AS tma_horas
FROM fato_chamados AS f
JOIN dim_equipe    AS e ON e.id_equipe = f.id_equipe
GROUP BY e.equipe
ORDER BY pct_sla;            -- do pior para o melhor
