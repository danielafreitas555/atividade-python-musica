dicionario_substituicao = {
    'a': '!', 'A': '!',
    'e': '@', 'E': '@',
    'i': '#', 'I': '#',
    'o': '$', 'O': '$',
    'u': '%', 'U': '%'
}

try:
    with open("musica.txt", "r", encoding="utf-8") as arquivo_origem:
        conteudo = arquivo_origem.read()
    
    conteudo_codificado = "".join(dicionario_substituicao.get(char, char) for char in conteudo)
    
    nome_saida = input("Digite o nome do arquivo de saída (ex: musica_codificada.txt): ")
    
    with open(nome_saida, "w", encoding="utf-8") as arquivo_destino:
        arquivo_destino.write(conteudo_codificado)
        
    print("\nA conversão foi concluída com sucesso!")

except FileNotFoundError:
    print("Erro: O arquivo 'musica.txt' não foi encontrado no mesmo diretório.")
except Exception as e:
    print(f"Ocorreu um erro: {e}")
