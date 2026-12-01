-- 03_visao_geral.sql
-- Pergunta: como está a central de atendimento no geral (KPIs do ano)?
SET search_path TO service_desk;

SELECT
    COUNT(*)                                              AS total_chamados,
    COUNT(*) FILTER (WHERE status = 'Em aberto')          AS backlog,
    ROUND(AVG(minutos_primeira_resposta), 1)              AS tpr_min,
    ROUND(AVG(horas_resolucao) 
        FILTER 
            (WHERE status = 'Resolvido'
                AND flag_inconsistente = 'Não'), 1)  
                    AS tma_horas,
    ROUND(100.0 * COUNT(*) 
        FILTER (WHERE dentro_sla = 'Sim') / COUNT(dentro_sla), 1) AS pct_sla,
    ROUND(100.0 * COUNT(*) FILTER (WHERE fcr = 'Sim') / COUNT(fcr), 1)               AS pct_fcr,
    ROUND(100.0 * COUNT(*) FILTER (WHERE nota_satisfacao >= 4) / COUNT(nota_satisfacao), 1) AS pct_csat
FROM fato_chamados;