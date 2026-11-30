-- 06_desempenho_por_canal.sql
-- Pergunta: qual canal responde mais rápido, resolve mais no 1º contato e satisfaz mais?
SET search_path TO service_desk;

SELECT
    c.canal,
    COUNT(*) AS chamados,
    ROUND(AVG(f.minutos_primeira_resposta), 1) AS tpr_min,
    ROUND(100.0 * COUNT(*) FILTER (WHERE f.fcr = 'Sim') / COUNT(f.fcr), 1) AS pct_fcr,
    ROUND(100.0 * COUNT(*) FILTER (WHERE f.nota_satisfacao >= 4)
          / COUNT(f.nota_satisfacao), 1) AS pct_csat
FROM fato_chamados AS f
JOIN dim_canal     AS c ON c.id_canal = f.id_canal
GROUP BY c.canal
ORDER BY tpr_min DESC;        -- do mais lento para o mais rápido