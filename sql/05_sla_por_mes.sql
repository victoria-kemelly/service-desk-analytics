-- 05_sla_por_mes.sql
-- Pergunta: o SLA piora em algum período? Comparação entre o geral e a equipe de ERP
SET search_path TO service_desk;

SELECT
    TO_CHAR(f.data_abertura, 'YYYY-MM') AS mes,
    ROUND(100.0 * COUNT(*) FILTER (WHERE f.dentro_sla = 'Sim')
          / COUNT(f.dentro_sla), 1) AS pct_sla_geral,
    ROUND(100.0 * COUNT(*) FILTER (WHERE f.dentro_sla = 'Sim' AND e.equipe = 'N2 Sistemas/ERP')
          / COUNT(f.dentro_sla) FILTER (WHERE e.equipe = 'N2 Sistemas/ERP'), 1) AS pct_sla_erp
FROM fato_chamados AS f
JOIN dim_equipe    AS e ON e.id_equipe = f.id_equipe
GROUP BY mes
ORDER BY mes;
