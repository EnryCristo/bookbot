from stats import count_words, counting_characters, lista_de_dicionarios
import sys

def get_book_text(path_file):
    with open(path_file) as f:
        file_contents = f.read()
        return file_contents
    
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")

    caminho_do_livro = sys.argv[1]
    
    livro = get_book_text(caminho_do_livro)
    
    # Contar as palavras
    qnt_palavras = count_words(livro)
    print("----------- Word Count ----------")
    print(f"Found {qnt_palavras} total words")

    # Contar quantos caracteres aparecem e montar seu dicionario
    relacao = counting_characters(livro)
    
    #testar funcao
    lista_de_dicionarios(relacao)

main()