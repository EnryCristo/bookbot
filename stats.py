def count_words(livro):
    vocabulario = livro.split()
    return len(vocabulario)

def counting_characters(texto):
    texto = texto.lower()
    vocabulario = {}

    for c in texto:
        if c in vocabulario:
            vocabulario[c] += 1
        else:
            vocabulario[c] = 1
    
    return vocabulario

def sort_on(items):
    return items["num"]

def lista_de_dicionarios(dicionario_caracteres):
    print("--------- Character Count -------")
    listona = []

    for c in dicionario_caracteres:
        listona.append({"char": c, "num": dicionario_caracteres[c]})

    listona.sort(reverse=True, key=sort_on)

    for dicionariozinho in listona:
        letra = dicionariozinho["char"]
        soma = dicionariozinho["num"]
        if letra.isalpha():
            print(f"{letra}: {soma}")
        
    
    print("============= END ===============")

