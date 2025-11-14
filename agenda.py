import sqlite3
class Agenda:
    def __init__(self):
        DB_PATH = "POO_BD/agenda.db"
        self.conn = sqlite3.connect(DB_PATH)
        self.cursor = self.conn.cursor()
        
    def __del__(self):
        self.conn.close()
        
    def inserir_contato(self):

        nome = input("Nome do contato: ")
        email = input("Email: ")
        endereco = input("Endereço: ")
        
        self.cursor.execute("""
        INSERT INTO contato (nome, email, endereco)
        VALUES(?, ?, ?)                
        """, (nome, email, endereco))
        
        id_contato = self.cursor.lastrowid
        
        print("\n ---Telefones---")
        while True:
            numero = input("Digite um telefone ou ENTER para parar: ")
            if numero == "":
                break
            self.cursor.execute("""
                INSERT INTO telefone (id_contato, numero)
                VALUES (?, ?)
                """, (id_contato, numero))
            
        self.conn.commit()
        print("Contato inserido com sucesso!")
        
    
    def listar_contato(self):
       
        self.cursor.execute("SELECT * FROM contato")
        contatos = self.cursor.fetchall()
        
        if not contatos:
            print("Nenhum contato encontrado.")
            return
        
        for c in contatos:
            print(f"\nID: {c[0]} | Nome: {c[1]} | Email: {c[2]} | Endereço: {c[3]} ")
            
            self.cursor.execute("SELECT numero FROM telefone WHERE id_contato = ?", (c[0],))
            telefones = self.cursor.fetchall()
            print(" Telefones: ")
            for t in telefones:
                print(" -", t[0])
                
    
        
    def atualizar_contato(self):

        id_contato = input("ID do contato a atualizar: ")
        
        nome = input("Novo nome: ")
        email = input("Novo email: ")
        end = input("Novo endereço: ")
        
        self.cursor.execute("""
            UPDATE contato
            SET nome = ?, email = ?, endereco = ?
            WHERE id_contato = ?           
            """, (nome, email, end, id_contato))
        
        self.conn.commit()
        print("Contato atualizado")
        
    def excluir_contato(self):

        id_contato = input("Contato a excluir: ")
        
        self.cursor.execute("DELETE FROM telefone WHERE id_contato = ?", (id_contato))
        self.cursor.execute("DELETE FROM contato WHERE id_contato = ?", (id_contato))
        
        self.conn.commit()
        print("Contato excluido com sucesso")