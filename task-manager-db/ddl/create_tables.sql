-- DDL: Criação das tabelas do Sistema de Gerenciamento de Tarefas

CREATE TABLE IF NOT EXISTS usuarios (
    id_usuario  SERIAL PRIMARY KEY,
    nome        VARCHAR(100)  NOT NULL,
    email       VARCHAR(150)  NOT NULL UNIQUE,
    senha       VARCHAR(255)  NOT NULL,
    data_cadastro TIMESTAMP   NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS categorias (
    id_categoria SERIAL PRIMARY KEY,
    nome         VARCHAR(80)  NOT NULL UNIQUE,
    descricao    TEXT
);

CREATE TABLE IF NOT EXISTS tarefas (
    id_tarefa       SERIAL PRIMARY KEY,
    titulo          VARCHAR(200) NOT NULL,
    descricao       TEXT,
    status          VARCHAR(20)  NOT NULL DEFAULT 'pendente'
                        CHECK (status IN ('pendente', 'em_andamento', 'concluida')),
    data_criacao    TIMESTAMP    NOT NULL DEFAULT NOW(),
    data_vencimento DATE,
    id_usuario      INTEGER      NOT NULL REFERENCES usuarios(id_usuario) ON DELETE CASCADE,
    id_categoria    INTEGER               REFERENCES categorias(id_categoria) ON DELETE SET NULL
);

CREATE INDEX IF NOT EXISTS idx_tarefas_usuario   ON tarefas(id_usuario);
CREATE INDEX IF NOT EXISTS idx_tarefas_categoria ON tarefas(id_categoria);
CREATE INDEX IF NOT EXISTS idx_tarefas_status    ON tarefas(status);
