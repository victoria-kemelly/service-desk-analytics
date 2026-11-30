-- =====================================================
-- 00_criar_tabelas.sql
-- Cria o schema e as tabelas do modelo estrela
-- Projeto: Service Desk Analytics (dados fictícios)
-- =====================================================

CREATE SCHEMA IF NOT EXISTS service_desk;
SET search_path TO service_desk;

-- ---------- Dimensões (criadas primeiro) ----------
CREATE TABLE dim_canal (
    id_canal        INT PRIMARY KEY,
    canal           VARCHAR(30) NOT NULL
);

CREATE TABLE dim_prioridade (
    id_prioridade   INT PRIMARY KEY,
    prioridade      VARCHAR(20) NOT NULL,
    prazo_sla_horas NUMERIC(5,1)            -- vazio para "Não informada"
);

CREATE TABLE dim_categoria (
    id_categoria    INT PRIMARY KEY,
    categoria       VARCHAR(50) NOT NULL,
    grupo           VARCHAR(30)
);

CREATE TABLE dim_equipe (
    id_equipe       INT PRIMARY KEY,
    equipe          VARCHAR(22) NOT NULL,
    nivel           VARCHAR(2) NOT NULL
);

CREATE TABLE dim_atendente (
    id_atendente    INT PRIMARY KEY,
    atendente       VARCHAR(60) NOT NULL,
    id_equipe       INT REFERENCES dim_equipe (id_equipe)
);

CREATE TABLE dim_cliente (
    id_cliente       INT PRIMARY KEY,
    empresa          VARCHAR(40) NOT NULL,
    area_solicitante VARCHAR(40) NOT NULL
);

-- ---------- Fato (criada por último) ----------
CREATE TABLE fato_chamados (
    id_chamado                VARCHAR(15) PRIMARY KEY,
    data_abertura             TIMESTAMP NOT NULL,
    data_abertura_dia         DATE NOT NULL,
    data_primeira_resposta    TIMESTAMP,
    data_resolucao            TIMESTAMP,
    status                    VARCHAR(15) NOT NULL,
    id_canal                  INT REFERENCES dim_canal (id_canal),
    id_prioridade             INT REFERENCES dim_prioridade (id_prioridade),
    id_categoria              INT REFERENCES dim_categoria (id_categoria),
    id_equipe                 INT REFERENCES dim_equipe (id_equipe),
    id_atendente              INT REFERENCES dim_atendente (id_atendente),
    id_cliente                INT REFERENCES dim_cliente (id_cliente),
    escalonado                VARCHAR(3),
    reaberto                  VARCHAR(3),
    nota_satisfacao           SMALLINT,
    minutos_primeira_resposta NUMERIC(10,1),
    horas_resolucao           NUMERIC(10,2),
    dentro_sla                VARCHAR(3),
    fcr                       VARCHAR(3),
    flag_inconsistente        VARCHAR(3)
);