-- =====================================================
-- 01_conferir_carga.sql
-- Confere se a importação dos CSVs para o PostgreSQL deu certo
-- =====================================================
SET search_path TO service_desk;

-- 1) Quantas linhas entraram em cada tabela?
--    Esperado: fato 12968 | canal 4 | prioridade 5 | categoria 10
--              equipe 4 | atendente 14 | cliente 32
SELECT 'fato_chamados' AS tabela, COUNT(*) AS linhas FROM fato_chamados
UNION ALL SELECT 'dim_canal',      COUNT(*) FROM dim_canal
UNION ALL SELECT 'dim_prioridade', COUNT(*) FROM dim_prioridade
UNION ALL SELECT 'dim_categoria',  COUNT(*) FROM dim_categoria
UNION ALL SELECT 'dim_equipe',     COUNT(*) FROM dim_equipe
UNION ALL SELECT 'dim_atendente',  COUNT(*) FROM dim_atendente
UNION ALL SELECT 'dim_cliente',    COUNT(*) FROM dim_cliente;

-- 2) Os acentos e o campo vazio entraram certos?
SELECT * FROM dim_prioridade;

-- 3) Os campos vazios viraram NULL?
--    Esperado: resolucao_nula 235 | nota_nula 8464 | sla_nulo 334 | sla_texto_vazio 0
SELECT
    COUNT(*) FILTER (WHERE data_resolucao IS NULL)  AS resolucao_nula,
    COUNT(*) FILTER (WHERE nota_satisfacao IS NULL) AS nota_nula,
    COUNT(*) FILTER (WHERE dentro_sla IS NULL)      AS sla_nulo,
    COUNT(*) FILTER (WHERE dentro_sla = '')         AS sla_texto_vazio
FROM fato_chamados;