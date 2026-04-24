-- DQL: Consultas com INNER JOIN e LEFT JOIN

-- ─────────────────────────────────────────────
-- 1. INNER JOIN: tarefas + categorias + usuário
--    (apenas tarefas que possuem categoria)
-- ─────────────────────────────────────────────
SELECT
    t.id_tarefa,
    t.titulo,
    t.status,
    t.data_vencimento,
    c.nome         AS categoria,
    u.nome         AS usuario
FROM tarefas t
INNER JOIN categorias c ON c.id_categoria = t.id_categoria
INNER JOIN usuarios   u ON u.id_usuario   = t.id_usuario
ORDER BY u.nome, t.data_criacao;

-- ─────────────────────────────────────────────
-- 2. LEFT JOIN: todas as categorias e contagem de tarefas
--    (inclui categorias sem nenhuma tarefa)
-- ─────────────────────────────────────────────
SELECT
    c.id_categoria,
    c.nome                        AS categoria,
    COUNT(t.id_tarefa)            AS total_tarefas,
    COUNT(CASE WHEN t.status = 'concluida'    THEN 1 END) AS concluidas,
    COUNT(CASE WHEN t.status = 'pendente'     THEN 1 END) AS pendentes,
    COUNT(CASE WHEN t.status = 'em_andamento' THEN 1 END) AS em_andamento
FROM categorias c
LEFT JOIN tarefas t ON t.id_categoria = c.id_categoria
GROUP BY c.id_categoria, c.nome
ORDER BY total_tarefas DESC;

-- ─────────────────────────────────────────────
-- 3. Tarefas de um usuário específico (filtro por id)
-- ─────────────────────────────────────────────
SELECT
    t.id_tarefa,
    t.titulo,
    t.status,
    t.data_criacao,
    t.data_vencimento,
    COALESCE(c.nome, 'Sem categoria') AS categoria
FROM tarefas t
LEFT JOIN categorias c ON c.id_categoria = t.id_categoria
WHERE t.id_usuario = 1
ORDER BY t.data_criacao ASC;

-- ─────────────────────────────────────────────
-- 4. Resumo de tarefas por usuário
-- ─────────────────────────────────────────────
SELECT
    u.nome                              AS usuario,
    COUNT(t.id_tarefa)                  AS total,
    COUNT(CASE WHEN t.status = 'concluida' THEN 1 END) AS concluidas,
    COUNT(CASE WHEN t.status = 'pendente'  THEN 1 END) AS pendentes
FROM usuarios u
LEFT JOIN tarefas t ON t.id_usuario = u.id_usuario
GROUP BY u.id_usuario, u.nome
ORDER BY total DESC;
