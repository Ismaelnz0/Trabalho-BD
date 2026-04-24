from db_connection import get_connection


def fazer_login():
    print("\n" + "=" * 45)
    print("   SISTEMA DE GERENCIAMENTO DE TAREFAS")
    print("=" * 45)
    tentativas = 3
    while tentativas > 0:
        email = input("\nE-mail: ").strip()
        senha = input("Senha : ").strip()
        usuario = _autenticar(email, senha)
        if usuario:
            print(f"\nBem-vindo(a), {usuario['nome']}!")
            return usuario
        tentativas -= 1
        print(f"[!] Credenciais inválidas. Tentativas restantes: {tentativas}")
    print("\nAcesso bloqueado. Encerrando.")
    return None


def _autenticar(email: str, senha: str):
    sql = """
        SELECT id_usuario, nome, email
        FROM usuarios
        WHERE email = %s AND senha = %s
    """
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, (email, senha))
            row = cur.fetchone()
            if row:
                return {"id_usuario": row[0], "nome": row[1], "email": row[2]}
            return None
    finally:
        conn.close()
