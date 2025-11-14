import sqlite3

conn = sqlite3.connect("POO_BD/agenda.db")
cursor = conn.cursor()

conn.execute("""
CREATE TABLE IF NOT EXISTS contato (
    id_contato INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT,
    endereco TEXT
);         
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS telefone (
    id_tel INTEGER PRIMARY KEY AUTOINCREMENT,
    id_contato INTEGER NOT NULL,
    numero TEXT NOT NULL,
    FOREIGN KEY (id_contato) REFERENCES contato (id_contato)
);             
""")

conn.commit()
conn.close()
print("Banco de dados criado com sucesso!")