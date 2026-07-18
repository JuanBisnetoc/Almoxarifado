CREATE TABLE IF NOT EXISTS equipamentos(
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    numero_serie TEXT UNIQUE NOT NULL,
    marca TEXT NOT NULL,
    modelo TEXT NOT NULL,
    responsavel TEXT,
    status TEXT NOT NULL DEFAULT 'Funcionando',
    data_cadastro TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS historico_equipamentos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    equipamento_id INTEGER NOT NULL,
    campo TEXT NOT NULL,
    valor_anterior TEXT,
    valor_novo TEXT,
    data_alteracao TEXT NOT NULL,
    FOREIGN KEY (equipamento_id) REFERENCES equipamentos(id)
);