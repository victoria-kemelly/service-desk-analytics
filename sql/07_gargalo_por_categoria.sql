-- 07_gargalo_por_categoria.sql
-- Pergunta: quais categorias concentram os chamados fora do prazo?
SET search_path TO service_desk;

SELECT
    cat.categoria,
    e.equipe,
    COUNT(*)                                        AS chamados,
    COUNT(*) FILTER (WHERE f.dentro_sla = 'Não')    AS fora_do_prazo,
    ROUND(100.0 * COUNT(*) FILTER (WHERE f.dentro_sla = 'Sim')
          / COUNT(f.dentro_sla), 1)                 AS pct_sla,
    ROUND(100.0 * COUNT(*) FILTER (WHERE f.reaberto = 'Sim')
          / COUNT(*), 1)                            AS pct_reabertura
FROM fato_chamados AS f
JOIN dim_categoria AS cat ON cat.id_categoria = f.id_categoria
JOIN dim_equipe    AS e   ON e.id_equipe      = f.id_equipe
GROUP BY cat.categoria, e.equipe
HAVING COUNT(*) FILTER (WHERE f.dentro_sla = 'Não') >= 100   -- só os casos relevantes
ORDER BY fora_do_prazo DESC;
