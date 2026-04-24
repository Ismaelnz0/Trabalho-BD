-- DML: Dados fictícios para testes

-- Usuários (senhas em texto plano apenas para demonstração acadêmica)
INSERT INTO usuarios (nome, email, senha) VALUES
    ('Ana Souza',      'ana@email.com',     'ana123'),
    ('Bruno Lima',     'bruno@email.com',   'bru456'),
    ('Carla Mendes',   'carla@email.com',   'carla789'),
    ('Diego Rocha',    'diego@email.com',   'diego321');

-- Categorias
INSERT INTO categorias (nome, descricao) VALUES
    ('Trabalho',     'Tarefas relacionadas ao ambiente profissional'),
    ('Pessoal',      'Tarefas de desenvolvimento pessoal e vida cotidiana'),
    ('Estudos',      'Atividades acadêmicas e cursos'),
    ('Saúde',        'Rotinas de exercícios, consultas e bem-estar'),
    ('Finanças',     'Controle de gastos, investimentos e contas');

-- Tarefas
INSERT INTO tarefas (titulo, descricao, status, data_vencimento, id_usuario, id_categoria) VALUES
    ('Entregar relatório mensal',  'Relatório de desempenho Q1',         'pendente',      '2026-05-10', 1, 1),
    ('Reunião com cliente',        'Alinhar escopo do projeto',          'em_andamento',  '2026-04-25', 1, 1),
    ('Ler livro de psicologia',    'Capítulos 4 a 7',                    'pendente',      '2026-05-20', 1, 2),
    ('Prova de Banco de Dados',    'Revisar SQL e normalização',         'pendente',      '2026-04-30', 1, 3),
    ('Academia',                   'Treino de musculação — perna',       'concluida',     '2026-04-21', 2, 4),
    ('Pagar fatura do cartão',     'Vence dia 05 do mês seguinte',      'pendente',      '2026-05-05', 2, 5),
    ('Preparar apresentação',      'Slides para defesa do TCC',         'em_andamento',  '2026-05-15', 2, 3),
    ('Comprar mantimentos',        'Lista de mercado da semana',        'concluida',     '2026-04-20', 3, 2),
    ('Consulta médica',            'Check-up anual',                    'pendente',      '2026-05-12', 3, 4),
    ('Atualizar currículo',        'Adicionar experiências recentes',   'pendente',      '2026-04-28', 3, 1),
    ('Curso de Python online',     'Módulo 5 — APIs REST',              'em_andamento',  '2026-06-01', 4, 3),
    ('Planejar orçamento mensal',  'Maio 2026',                         'pendente',      '2026-04-30', 4, 5),
    ('Meditação diária',           '15 minutos pela manhã',             'concluida',     '2026-04-21', 4, 4),
    ('Revisão de código',          'Pull request do módulo de login',   'pendente',       NULL,        4, 1),
    ('Aprender Docker',            'Containers e docker-compose',       'pendente',      '2026-05-30', 1, 3);
