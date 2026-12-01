-- 08_csat_vs_sla.sql
-- Pergunta: chamados resolvidos fora do prazo têm satisfação menor?
SET search_path TO service_desk;

-- Etapa 1: só os chamados que têm nota E avaliação de SLA
WITH chamados_avaliados AS (
    SELECT dentro_sla, nota_satisfacao
    FROM fato_chamados
    WHERE nota_satisfacao IS NOT NULL
      AND dentro_sla IS NOT NULL
)
-- Etapa 2: compara a satisfação dentro e fora do prazo
SELECT
    CASE WHEN dentro_sla = 'Sim' THEN 'Dentro do prazo'
         ELSE 'Fora do prazo'
    END                                    AS situacao,
    COUNT(*)                               AS respostas,
    ROUND(AVG(nota_satisfacao), 2)         AS nota_media,
    ROUND(100.0 * COUNT(*) FILTER (WHERE nota_satisfacao >= 4)
          / COUNT(*), 1)                   AS pct_csat
FROM chamados_avaliados
GROUP BY situacao
ORDER BY situacao;
