from db_connection import get_connection


def relatorio_inner_join(id_usuario: int):
    """INNER JOIN tarefas + categorias (somente tarefas COM categoria)."""
    print("\n--- RELATÓRIO: Tarefas por Categoria (INNER JOIN) ---")
    sql = """
        SELECT t.titulo, t.status, t.data_vencimento, c.nome AS categoria
        FROM tarefas t
        INNER JOIN categorias c ON c.id_categoria = t.id_categoria
        WHERE t.id_usuario = %s
        ORDER BY c.nome, t.data_criacao
    """
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, (id_usuario,))
            rows = cur.fetchall()
    finally:
        conn.close()

    if not rows:
        print("Nenhuma tarefa com categoria atribuída.")
        return

    sep = "-" * 75
    print(f"\n{sep}")
    print(f"{'Título':<32} {'Status':<14} {'Vencimento':<12} {'Categoria'}")
    print(sep)
    for titulo, status, venc, cat in rows:
        venc_str = str(venc) if venc else "—"
        print(f"{titulo[:31]:<32} {status:<14} {venc_str:<12} {cat}")
    print(sep)
    print(f"Total: {len(rows)} tarefa(s) com categoria.")


def relatorio_left_join():
    """LEFT JOIN categorias + tarefas (TODAS as categorias, mesmo sem tarefas)."""
    print("\n--- RELATÓRIO: Categorias e Contagem de Tarefas (LEFT JOIN) ---")
    sql = """
        SELECT
            c.nome                                                    AS categoria,
            COUNT(t.id_tarefa)                                        AS total,
            COUNT(CASE WHEN t.status = 'concluida'    THEN 1 END)    AS concluidas,
            COUNT(CASE WHEN t.status = 'pendente'     THEN 1 END)    AS pendentes,
            COUNT(CASE WHEN t.status = 'em_andamento' THEN 1 END)    AS em_andamento
        FROM categorias c
        LEFT JOIN tarefas t ON t.id_categoria = c.id_categoria
        GROUP BY c.id_categoria, c.nome
        ORDER BY total DESC
    """
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql)
            rows = cur.fetchall()
    finally:
        conn.close()

    sep = "-" * 70
    print(f"\n{sep}")
    print(f"{'Categoria':<20} {'Total':<8} {'Concluídas':<12} {'Pendentes':<10} {'Em andamento'}")
    print(sep)
    for cat, total, conc, pend, em_and in rows:
        print(f"{cat:<20} {total:<8} {conc:<12} {pend:<10} {em_and}")
    print(sep)
