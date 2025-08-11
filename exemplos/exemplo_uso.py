#!/usr/bin/env python3
"""
Exemplo de uso da biblioteca de transcrição Whisper.
"""

from transcricao_whisper import TranscricaoWhisper
from utils import obter_arquivos_suportados, criar_diretorio_saida


def exemplo_basico():
    """Exemplo básico de transcrição de um arquivo."""
    
    print("=== Exemplo Básico ===")
    
    # Inicializar transcritor
    transcritor = TranscricaoWhisper(model_name="base")
    
    # Arquivo de exemplo (substitua pelo seu arquivo)
    arquivo_audio = "exemplo_audio.mp3"
    
    try:
        # Transcrever arquivo
        resultado = transcritor.transcrever_arquivo(arquivo_audio, verbose=True)
        
        # Mostrar resultado
        print(f"\nTexto transcrito:")
        print(resultado['texto'])
        
        # Salvar em arquivo
        transcritor.salvar_transcricao(resultado, "transcricao_basica.txt")
        
    except FileNotFoundError:
        print(f"Arquivo '{arquivo_audio}' não encontrado.")
        print("Substitua pelo caminho do seu arquivo de áudio.")


def exemplo_com_timestamps():
    """Exemplo de transcrição com timestamps."""
    
    print("\n=== Exemplo com Timestamps ===")
    
    # Inicializar transcritor
    transcritor = TranscricaoWhisper(model_name="base")
    
    arquivo_audio = "exemplo_audio.mp3"
    
    try:
        # Transcrever com timestamps
        resultado = transcritor.transcrever_arquivo(arquivo_audio)
        
        # Salvar com timestamps
        transcritor.salvar_transcricao(
            resultado, 
            "transcricao_com_timestamps.txt",
            incluir_timestamps=True
        )
        
        print("Transcrição com timestamps salva!")
        
    except FileNotFoundError:
        print(f"Arquivo '{arquivo_audio}' não encontrado.")


def exemplo_lote():
    """Exemplo de processamento em lote."""
    
    print("\n=== Exemplo Processamento em Lote ===")
    
    # Inicializar transcritor
    transcritor = TranscricaoWhisper(model_name="base")
    
    # Diretório com arquivos de áudio
    diretorio_entrada = "audios/"
    diretorio_saida = "transcricoes/"
    
    try:
        # Obter arquivos suportados
        arquivos = obter_arquivos_suportados(diretorio_entrada)
        
        if not arquivos:
            print(f"Nenhum arquivo encontrado em '{diretorio_entrada}'")
            return
        
        # Criar diretório de saída
        criar_diretorio_saida(diretorio_saida)
        
        print(f"Processando {len(arquivos)} arquivos...")
        
        # Processar cada arquivo
        for i, arquivo in enumerate(arquivos, 1):
            print(f"\nProcessando {i}/{len(arquivos)}: {arquivo.name}")
            
            try:
                # Transcrever
                resultado = transcritor.transcrever_arquivo(arquivo)
                
                # Salvar
                nome_saida = f"{arquivo.stem}.txt"
                caminho_saida = f"{diretorio_saida}/{nome_saida}"
                
                transcritor.salvar_transcricao(resultado, caminho_saida)
                
                print(f"✓ Salvo em: {caminho_saida}")
                
            except Exception as e:
                print(f"✗ Erro ao processar {arquivo.name}: {str(e)}")
                continue
        
        print(f"\nProcessamento concluído!")
        
    except FileNotFoundError:
        print(f"Diretório '{diretorio_entrada}' não encontrado.")
        print("Crie o diretório e adicione arquivos de áudio.")


def exemplo_diferentes_modelos():
    """Exemplo comparando diferentes modelos."""
    
    print("\n=== Exemplo Diferentes Modelos ===")
    
    arquivo_audio = "exemplo_audio.mp3"
    
    try:
        # Testar modelos diferentes
        modelos = ["tiny", "base", "small"]
        
        for modelo in modelos:
            print(f"\nTestando modelo '{modelo}'...")
            
            transcritor = TranscricaoWhisper(model_name=modelo)
            resultado = transcritor.transcrever_arquivo(arquivo_audio)
            
            print(f"Tempo de processamento: {resultado['tempo_processamento_formatado']}")
            print(f"Texto: {resultado['texto'][:100]}...")
            
    except FileNotFoundError:
        print(f"Arquivo '{arquivo_audio}' não encontrado.")


def exemplo_configuracao_avancada():
    """Exemplo com configurações avançadas."""
    
    print("\n=== Exemplo Configuração Avançada ===")
    
    arquivo_audio = "exemplo_audio.mp3"
    
    try:
        # Configurar transcritor
        transcritor = TranscricaoWhisper(
            model_name="base",
            device="cpu"  # Forçar uso de CPU
        )
        
        # Transcrever com configurações específicas
        resultado = transcritor.transcrever_arquivo(
            arquivo_audio,
            idioma="pt",  # Forçar português
            temperatura=0.2,  # Pouco criativo
            verbose=True
        )
        
        print(f"Idioma detectado: {resultado['idioma_detectado']}")
        print(f"Modelo usado: {resultado['modelo_usado']}")
        
        # Salvar com configurações especiais
        transcritor.salvar_transcricao(
            resultado,
            "transcricao_avancada.txt",
            incluir_timestamps=True,
            incluir_metadados=True
        )
        
    except FileNotFoundError:
        print(f"Arquivo '{arquivo_audio}' não encontrado.")


if __name__ == "__main__":
    print("Exemplos de uso da biblioteca de transcrição Whisper")
    print("=" * 50)
    
    # Executar exemplos
    exemplo_basico()
    exemplo_com_timestamps()
    exemplo_lote()
    exemplo_diferentes_modelos()
    exemplo_configuracao_avancada()
    
    print("\nTodos os exemplos foram executados!")
    print("Verifique os arquivos de saída gerados.")
