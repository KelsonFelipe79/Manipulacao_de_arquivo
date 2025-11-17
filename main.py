arquivo_entrada = "entrada.txt"
arquivo_saida = "saida.txt"

print(f"Iniciando processamento de '{arquivo_entrada}'...")

try:

    with open(arquivo_entrada, 'r', encoding='utf-8') as f_in, \
            open(arquivo_saida, 'w', encoding='utf-8') as f_out:


        linhas_processadas = 0
        linhas_ignoradas = 0


        for linha in f_in:

            if "ignorar" in linha:
                linhas_ignoradas += 1
                continue

            linha_modificada = linha.replace("problema", "desafio")
            linha_modificada = linha_modificada.replace("problemas", "desafios")


            f_out.write(linha_modificada)
            linhas_processadas += 1

    print("-" * 30)
    print("Processamento concluído com sucesso!")
    print(f"Arquivo '{arquivo_saida}' gerado.")
    print(f"Linhas processadas e gravadas: {linhas_processadas}")
    print(f"Linhas ignoradas: {linhas_ignoradas}")

except FileNotFoundError:
    print(f"Erro: Arquivo '{arquivo_entrada}' não encontrado.")
    print("Por favor, crie o arquivo 'entrada.txt' antes de executar.")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")