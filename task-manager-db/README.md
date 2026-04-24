# Task Manager – Sistema de Gerenciamento de Tarefas

Aplicação de console desenvolvida em Python com banco de dados PostgreSQL para gerenciar tarefas pessoais por usuário, com categorias, filtros de status, ordenação e relatórios com JOIN.

---

## Tecnologias utilizadas

| Tecnologia   | Versão recomendada |
|--------------|--------------------|
| Python       | 3.10+              |
| PostgreSQL   | 14+                |
| psycopg      | 3.x (psycopg3)     |

---

## Prints da aplicação

![Tela de Login](screenshots/login.png)
![Menu Principal](screenshots/menu_principal.png)
![Cadastrar Tarefa](screenshots/cadastrar_tarefa.png)
![Listar Tarefas](screenshots/listar_tarefas.png)
![Relatório INNER JOIN](screenshots/relatorio_inner_join.png)
![Relatório LEFT JOIN](screenshots/relatorio_left_join.png)

---

## Instruções de execução

### 1. Clonar o repositório

```bash
git clone https://github.com/seu_usuario/task-manager-db.git
cd task-manager-db
```

---

### 2. Criar o banco de dados no PostgreSQL

Abra o **SQL Shell (psql)** e execute:

```sql
CREATE DATABASE task_manager;
```

Conecte-se ao banco criado:

```sql
\c task_manager
```

---

### 3. Executar os scripts SQL

Ainda no SQL Shell, execute os scripts na ordem abaixo.

**Criar as tabelas (DDL):**
```sql
\i 'C:/caminho/do/projeto/ddl/create_tables.sql'
```

**Inserir os dados de teste (DML):**
```sql
\i 'C:/caminho/do/projeto/dml/insert_samples.sql'
```

> ⚠️ **Atenção:** use sempre barras `/` no caminho, mesmo no Windows. Se der erro, use o caminho absoluto completo, por exemplo: `\i 'C:/Users/seu_usuario/task-manager-db/ddl/create_tables.sql'`

**Confirmar que os dados foram inseridos:**
```sql
SELECT * FROM usuarios;
```
Deve retornar 4 usuários: Ana, Bruno, Carla e Diego.

---

### 4. Instalar a dependência Python

```bash
pip install psycopg[binary]
```

> ⚠️ **Atenção:** se tiver mais de uma versão do Python instalada, use o pip correspondente ao Python que vai rodar o projeto. Em caso de dúvida, use: `python -m pip install psycopg[binary]`

---

### 5. Configurar a conexão com o banco

Abra o arquivo `src/db_connection.py` e altere os valores:

```python
DB_HOST     = "localhost"
DB_USER     = "seu_usuario"   # normalmente "postgres"
DB_PASSWORD = "sua_senha"     # senha definida na instalação do PostgreSQL
DB_NAME     = "task_manager"
DB_PORT     = "5432"
```

> ⚠️ **Atenção:** se você configurou o PostgreSQL com autenticação `trust` no `pg_hba.conf`, deixe `DB_PASSWORD = ""` (string vazia).

---

### 6. Testar a conexão Python antes de rodar o sistema

Antes de executar o menu principal, teste a conexão com o banco criando um arquivo `src/teste_conexao.py`:

```python
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from db_connection import get_connection

try:
    conn = get_connection()
    print("Conexao bem-sucedida!")
    conn.close()
except Exception as e:
    print(f"Erro: {e}")
```

Execute:
```bash
cd src
python teste_conexao.py
```

Se aparecer `Conexao bem-sucedida!`, pode seguir para o próximo passo.

---

### 7. Executar o sistema

```bash
cd src
python main.py
```

**Login de teste:**
| E-mail             | Senha    |
|--------------------|----------|
| ana@email.com      | ana123   |
| bruno@email.com    | bru456   |
| carla@email.com    | carla789 |
| diego@email.com    | diego321 |

---

## Estrutura do projeto

```
task-manager-db/
├── diagrama/
│   └── der.mmd              # Diagrama Entidade-Relacionamento (Mermaid)
├── ddl/
│   └── create_tables.sql    # Criação das tabelas
├── dml/
│   └── insert_samples.sql   # Dados fictícios para teste
├── dql/
│   └── queries.sql          # Consultas com INNER JOIN e LEFT JOIN
├── src/
│   ├── db_connection.py     # Configuração da conexão com o banco
│   ├── login.py             # Autenticação do usuário
│   ├── crud.py              # Operações de cadastro, edição, exclusão e listagem
│   ├── queries_joins.py     # Relatórios com JOIN
│   └── main.py              # Menu principal
├── screenshots/             # (criar manualmente) capturas de tela
└── README.md
```

---

## Consultas JOIN utilizadas

### INNER JOIN – Tarefas com categoria

Retorna **somente** as tarefas que possuem uma categoria atribuída, exibindo título, status e nome da categoria.

```sql
SELECT t.titulo, t.status, c.nome AS categoria
FROM tarefas t
INNER JOIN categorias c ON c.id_categoria = t.id_categoria
WHERE t.id_usuario = %s;
```

> O `INNER JOIN` exclui tarefas sem categoria. Útil para relatórios que exigem classificação obrigatória.

---

### LEFT JOIN – Todas as categorias com contagem de tarefas

Retorna **todas** as categorias, mesmo as que não possuem nenhuma tarefa associada, exibindo a contagem total, concluídas e pendentes.

```sql
SELECT c.nome, COUNT(t.id_tarefa) AS total
FROM categorias c
LEFT JOIN tarefas t ON t.id_categoria = c.id_categoria
GROUP BY c.id_categoria, c.nome;
```

> O `LEFT JOIN` garante que categorias sem tarefas apareçam no relatório com contagem zero.

---

## Possíveis erros e soluções

### `psql não é reconhecido como comando`
O PostgreSQL não está no PATH do sistema.
**Solução:** use o **SQL Shell (psql)** instalado junto com o PostgreSQL (procure no menu Iniciar) ou adicione o caminho ao PATH:
```
C:\Program Files\PostgreSQL\<versão>\bin
```

---

### `conexão recusada` ou `could not connect to server`
O serviço do PostgreSQL não está rodando.
**Solução:** abra o **Gerenciador de Serviços do Windows** (`services.msc`), encontre `postgresql-x64-<versão>` e clique em **Iniciar**. Ou via PowerShell:
```powershell
Start-Service -Name postgresql*
```

---

### `senha de autenticação falhou` / `password authentication failed`
A senha em `db_connection.py` está incorreta.
**Solução 1:** corrija a senha no arquivo `src/db_connection.py`.
**Solução 2:** se não lembrar a senha, edite o arquivo `pg_hba.conf` e mude o método de autenticação para `trust` nas linhas de conexão local:
```
host    all    all    127.0.0.1/32    trust
host    all    all    ::1/128         trust
```
Depois reinicie o serviço do PostgreSQL e deixe `DB_PASSWORD = ""` no código.

---

### `arquivo .sql não encontrado` ao usar `\i`
O caminho fornecido está errado.
**Solução:** use o caminho absoluto com barras `/`, por exemplo:
```sql
\i 'C:/Users/seu_usuario/task-manager-db/ddl/create_tables.sql'
```
Ou navegue até a pasta do projeto antes de abrir o SQL Shell e use:
```sql
\i 'ddl/create_tables.sql'
```

---

### `ModuleNotFoundError: No module named 'psycopg'`
A biblioteca não foi instalada no ambiente correto.
**Solução:** execute:
```bash
python -m pip install psycopg[binary]
```
Se tiver múltiplas versões do Python, garanta que está usando o mesmo `python` que usa para rodar `main.py`.

---

### `relation "usuarios" does not exist` ou `tabela não existe`
Os scripts DDL não foram executados antes de rodar o programa.
**Solução:** volte ao **passo 3** e execute os scripts na ordem correta:
1. `create_tables.sql` (cria as tabelas)
2. `insert_samples.sql` (insere os dados)

---

### `banco de dados "task_manager" não existe`
O banco não foi criado antes de rodar o programa.
**Solução:** abra o SQL Shell e execute:
```sql
CREATE DATABASE task_manager;
```

---

## Link do vídeo demonstrativo

[Assista à demonstração aqui](SEU_LINK_AQUI)

---

> Projeto desenvolvido para a disciplina de Banco de Dados.
