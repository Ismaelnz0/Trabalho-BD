from db_connection import get_connection


# ──────────────────────────────────────────────
# Helpers internos
# ──────────────────────────────────────────────

def _listar_categorias():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id_categoria, nome FROM categorias ORDER BY nome")
            return cur.fetchall()
    finally:
        conn.close()


def _escolher_categoria():
    cats = _listar_categorias()
    print("\nCategorias disponíveis:")
    for c in cats:
        print(f"  {c[0]}. {c[1]}")
    print("  0. Sem categoria")
    escolha = input("Categoria (número): ").strip()
    return int(escolha) if escolha.isdigit() and int(escolha) != 0 else None


# ──────────────────────────────────────────────
# CREATE
# ──────────────────────────────────────────────

def cadastrar_tarefa(id_usuario: int):
    print("\n--- CADASTRAR TAREFA ---")
    titulo = input("Título: ").strip()
    if not titulo:
        print("[!] Título obrigatório.")
        return

    descricao      = input("Descrição (Enter para pular): ").strip() or None
    data_vencimento = input("Data de vencimento (AAAA-MM-DD, Enter para pular): ").strip() or None
    id_categoria   = _escolher_categoria()

    sql = """
        INSERT INTO tarefas (titulo, descricao, data_vencimento, id_usuario, id_categoria)
        VALUES (%s, %s, %s, %s, %s)
    """
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, (titulo, descricao, data_vencimento, id_usuario, id_categoria))
        conn.commit()
        print("[OK] Tarefa cadastrada com sucesso.")
    except Exception as e:
        conn.rollback()
        print(f"[ERRO] {e}")
    finally:
        conn.close()


# ──────────────────────────────────────────────
# UPDATE
# ──────────────────────────────────────────────

def atualizar_tarefa(id_usuario: int):
    print("\n--- ATUALIZAR TAREFA ---")
    listar_tarefas(id_usuario, exibir_ids=True)

    id_tarefa = input("\nID da tarefa a atualizar (0 para cancelar): ").strip()
    if not id_tarefa.isdigit():
        print("[!] ID inválido.")
        return
    if id_tarefa == "0":
        return

    if not _tarefa_pertence_ao_usuario(int(id_tarefa), id_usuario):
        print("[!] Tarefa não encontrada ou sem permissão.")
        return

    print("\nO que deseja atualizar?")
    print("  1. Título")
    print("  2. Descrição")
    print("  3. Status")
    print("  4. Data de vencimento")
    print("  5. Categoria")
    opcao = input("Opção: ").strip()

    campo_map = {
        "1": ("titulo",          "Novo título: "),
        "2": ("descricao",       "Nova descrição: "),
        "3": ("status",          "Novo status (pendente / em_andamento / concluida): "),
        "4": ("data_vencimento", "Nova data (AAAA-MM-DD): "),
    }

    if opcao in campo_map:
        campo, prompt = campo_map[opcao]
        novo_valor = input(prompt).strip() or None
        sql = f"UPDATE tarefas SET {campo} = %s WHERE id_tarefa = %s AND id_usuario = %s"
        params = (novo_valor, int(id_tarefa), id_usuario)
    elif opcao == "5":
        novo_valor = _escolher_categoria()
        sql = "UPDATE tarefas SET id_categoria = %s WHERE id_tarefa = %s AND id_usuario = %s"
        params = (novo_valor, int(id_tarefa), id_usuario)
    else:
        print("[!] Opção inválida.")
        return

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params)
        conn.commit()
        print("[OK] Tarefa atualizada.")
    except Exception as e:
        conn.rollback()
        print(f"[ERRO] {e}")
    finally:
        conn.close()


# ──────────────────────────────────────────────
# DELETE
# ──────────────────────────────────────────────

def excluir_tarefa(id_usuario: int):
    print("\n--- EXCLUIR TAREFA ---")
    listar_tarefas(id_usuario, exibir_ids=True)

    id_tarefa = input("\nID da tarefa a excluir (0 para cancelar): ").strip()
    if not id_tarefa.isdigit():
        print("[!] ID inválido.")
        return
    if id_tarefa == "0":
        return

    if not _tarefa_pertence_ao_usuario(int(id_tarefa), id_usuario):
        print("[!] Tarefa não encontrada ou sem permissão.")
        return

    confirmar = input("Confirmar exclusão? (s/N): ").strip().lower()
    if confirmar != "s":
        print("Operação cancelada.")
        return

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM tarefas WHERE id_tarefa = %s AND id_usuario = %s",
                (int(id_tarefa), id_usuario)
            )
        conn.commit()
        print("[OK] Tarefa excluída.")
    except Exception as e:
        conn.rollback()
        print(f"[ERRO] {e}")
    finally:
        conn.close()


# ──────────────────────────────────────────────
# READ com filtros
# ──────────────────────────────────────────────

def listar_tarefas(id_usuario: int, exibir_ids: bool = False):
    print("\n--- LISTAR TAREFAS ---")
    print("Filtrar por status:")
    print("  1. Todas")
    print("  2. Pendentes")
    print("  3. Em andamento")
    print("  4. Concluídas")
    filtro_op = input("Opção [1]: ").strip() or "1"

    status_map = {"2": "pendente", "3": "em_andamento", "4": "concluida"}
    status_filtro = status_map.get(filtro_op)

    print("\nOrdenar por data de criação:")
    print("  1. Crescente (mais antiga primeiro)")
    print("  2. Decrescente (mais nova primeiro)")
    ordem_op = input("Opção [1]: ").strip() or "1"
    ordem = "ASC" if ordem_op != "2" else "DESC"

    sql = """
        SELECT t.id_tarefa, t.titulo, t.status, t.data_criacao, t.data_vencimento,
               COALESCE(c.nome, 'Sem categoria') AS categoria
        FROM tarefas t
        LEFT JOIN categorias c ON c.id_categoria = t.id_categoria
        WHERE t.id_usuario = %s
    """
    params: list = [id_usuario]

    if status_filtro:
        sql += " AND t.status = %s"
        params.append(status_filtro)

    sql += f" ORDER BY t.data_criacao {ordem}"

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            rows = cur.fetchall()
    finally:
        conn.close()

    if not rows:
        print("Nenhuma tarefa encontrada.")
        return

    sep = "-" * 80
    print(f"\n{sep}")
    header = f"{'ID':<5} {'Título':<30} {'Status':<14} {'Vencimento':<12} {'Categoria'}"
    if not exibir_ids:
        header = f"{'Título':<32} {'Status':<14} {'Vencimento':<12} {'Categoria'}"
    print(header)
    print(sep)
    for r in rows:
        id_t, titulo, status, _, venc, cat = r
        venc_str = str(venc) if venc else "—"
        if exibir_ids:
            print(f"{id_t:<5} {titulo[:29]:<30} {status:<14} {venc_str:<12} {cat}")
        else:
            print(f"{titulo[:31]:<32} {status:<14} {venc_str:<12} {cat}")
    print(sep)


# ──────────────────────────────────────────────
# Utilitário de segurança
# ──────────────────────────────────────────────

def _tarefa_pertence_ao_usuario(id_tarefa: int, id_usuario: int) -> bool:
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT 1 FROM tarefas WHERE id_tarefa = %s AND id_usuario = %s",
                (id_tarefa, id_usuario)
            )
            return cur.fetchone() is not None
    finally:
        conn.close()
