import sys
import os

# Garante que o diretório src esteja no path quando executado diretamente
sys.path.insert(0, os.path.dirname(__file__))

from login import fazer_login
from crud import cadastrar_tarefa, atualizar_tarefa, excluir_tarefa, listar_tarefas
from queries_joins import relatorio_inner_join, relatorio_left_join


def menu_relatorios(usuario: dict):
    while True:
        print("\n=== RELATÓRIOS ===")
        print("  1. Tarefas com categoria (INNER JOIN)")
        print("  2. Todas as categorias e contagem (LEFT JOIN)")
        print("  0. Voltar")
        op = input("Opção: ").strip()
        if op == "1":
            relatorio_inner_join(usuario["id_usuario"])
        elif op == "2":
            relatorio_left_join()
        elif op == "0":
            break
        else:
            print("[!] Opção inválida.")


def menu_principal(usuario: dict):
    while True:
        print(f"\n{'=' * 45}")
        print(f"  Logado como: {usuario['nome']}")
        print(f"{'=' * 45}")
        print("  1. Cadastrar tarefa")
        print("  2. Atualizar tarefa")
        print("  3. Excluir tarefa")
        print("  4. Listar minhas tarefas")
        print("  5. Relatórios")
        print("  0. Sair")
        print(f"{'=' * 45}")
        op = input("Opção: ").strip()

        if op == "1":
            cadastrar_tarefa(usuario["id_usuario"])
        elif op == "2":
            atualizar_tarefa(usuario["id_usuario"])
        elif op == "3":
            excluir_tarefa(usuario["id_usuario"])
        elif op == "4":
            listar_tarefas(usuario["id_usuario"])
        elif op == "5":
            menu_relatorios(usuario)
        elif op == "0":
            print("Até logo!")
            sys.exit(0)
        else:
            print("[!] Opção inválida.")


if __name__ == "__main__":
    usuario = fazer_login()
    if usuario:
        menu_principal(usuario)
