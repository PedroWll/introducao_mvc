from controllers.livro_controller import LivroConteoller

def main():
    db_config = {
        "dbname" : "mvc_3b",
        "user" : "postgres",
        "passoword" : "wcc@2023",
        "host" : "127.0.0.1",
        "post" : "5433"
    }
    
    livro_controler = LivroConteoller(db_config)
    
    livro_controler.adicionar_livro(1, "O Senhor dos Anéis", "J.R.R", 1954, "978-3-16-14810-0")
    
if __name__ == "__main__":
    main()