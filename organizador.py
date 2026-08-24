import os
import shutil

# 1. Mapeamento de pastas e suas respectivas extensões
LOCAIS_ARQUIVOS = {
    "Imagens": [".png", ".jpg", ".jpeg", ".gif", ".svg"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Audio": [".mp3", ".wav", ".m4a"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Executaveis": [".exe", ".msi", ".dmg"]
}

# 2. Caminho da pasta que será organizada (Altere para o seu caminho se necessário)
caminho_downloads = os.path.expanduser("C:/Users/quote/Downloads")

def organizar_pasta(diretorio):
    # Lista todos os itens na pasta
    for arquivo in os.listdir(diretorio):
        caminho_completo_arquivo = os.path.join(diretorio, arquivo)
        
        # Ignora se for uma pasta em vez de um arquivo
        if os.path.isdir(caminho_completo_arquivo):
            continue

        # Separa o nome do arquivo da sua extensão (ex: .pdf)
        _, extensao = os.path.splitext(arquivo)
        extensao = extensao.lower()

        # Procura a pasta correspondente à extensão
        pasta_destino = "Outros"
        for pasta, extensoes in LOCAIS_ARQUIVOS.items():
            if extensao in extensoes:
                pasta_destino = pasta
                break

        # Se o arquivo não tiver extensão, ignora
        if not extensao:
            continue

        # Cria o caminho final do diretório de destino
        caminho_pasta_destino = os.path.join(diretorio, pasta_destino)

        # Cria a pasta de destino se ela não existir
        if not os.path.exists(caminho_pasta_destino):
            os.makedirs(caminho_pasta_destino)

        # Move o arquivo para a nova pasta
        caminho_final = os.path.join(caminho_pasta_destino, arquivo)
        shutil.move(caminho_completo_arquivo, caminho_final)
        print(f"Movido: {arquivo} -> {pasta_destino}/")

if __name__ == "__main__":
    print("Iniciando organização...")
    organizar_pasta(caminho_downloads)
    print("Organização concluída!")