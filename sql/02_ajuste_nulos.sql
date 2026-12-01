-- 02_ajuste_nulos.sql
-- Na importação, as colunas de texto vazias entraram como '' em vez de NULL.
-- Este script corrige isso.
SET search_path TO service_desk;

UPDATE fato_chamados
SET dentro_sla = NULLIF(dentro_sla, ''),
    fcr        = NULLIF(fcr, '');

-- Conferência
-- Esperado: sla_nulo 334 | sla_texto_vazio 0 | fcr_nulo 198 | fcr_texto_vazio 0
SELECT
    COUNT(*) FILTER (WHERE dentro_sla IS NULL) AS sla_nulo,
    COUNT(*) FILTER (WHERE dentro_sla = '')    AS sla_texto_vazio,
    COUNT(*) FILTER (WHERE fcr IS NULL)        AS fcr_nulo,
    COUNT(*) FILTER (WHERE fcr = '')           AS fcr_texto_vazio
FROM fato_chamados;
