import sqlite3

class Database():
    def __init__(self):
        pass

    def conectar_db(self):
        self.conexao = sqlite3.connect('dados_estrutura.db')

    def cursor(self):        
        
        return self.conexao.cursor()

    def desconectar_db(self):
        self.conexao.close()
    
    def criar_tabela_no(self):
        self.conectar_db()
        self.cursor().execute('''
        CREATE TABLE IF NOT EXISTS tabela_no(
                            n_no TEXT,
                            coord_x TEXT,
                            coord_y TEXT)
        ''')
        self.conexao.commit()
        self.cursor().close()
        self.desconectar_db()

    def inserir_no(self, n_no, coord_x, coord_y):
        print(f"Inserindo nó {n_no} com coordenadas ({coord_x}, {coord_y}) no banco de dados.")
        self.conectar_db()
        self.cursor().execute('''INSERT INTO tabela_no (n_no, coord_x, coord_y)
                            VALUES (?, ?, ?)''', (n_no, coord_x, coord_y))
        self.conexao.commit()
        self.cursor().close()
        self.desconectar_db()