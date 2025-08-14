from database.db import Database
from views.livro_view import LivroViews

class LivroConteoller:
    def __init__(self, db_config):
        self.db = Database(
            dbname=db_config["dbname"],
            user=db_config["user"],
            password=db_config["passoword"],
            host=db_config["host"],
            port=db_config["port"]
        )
        
        self.criar_tabela_se_nao_existir()
        self.view = LivroViews()
        
    def criar_tabela_se_nao_existir(self):
        conn = self.db.connect()
        if conn:
            cur = conn.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS livro (
                    id SERIAL PRIMARY KEY,
                    titulo VARCHAR(255) NOT NULL,
                    autor VARCHA(255) NOT NULL,
                    ano INTEGER,
                    isbn VARCHAR(20)
                )
            """)
            conn.commit()
            cur.close()
            conn.close()
            
    def adicionar_livro(self, titulo, autor,ano, isbn):
        conn = self.db.connect()
        if conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT INT livros (id, titulo, autor, ano, isbn) VALUES (%s, %s, %s, %s, %s) ON CONFLICT (id) DO NOTHING",
                (id, titulo, autor, ano, isbn)
            )
            conn.commit()
            cur.close()
            conn.close()
            print("Livro adicionado com sucesso!")
        else:
            print("Erro ao conectar ao banco de dados.")
    
    def listar_livros(self, livros):
        self.view.mostrar_livro(livros)