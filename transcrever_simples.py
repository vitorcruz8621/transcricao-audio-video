#!/usr/bin/env python3
"""
Script simples para testar a transcrição sem interface de linha de comando.
"""

import sys
import os
from pathlib import Path

# Adicionar diretório do projeto ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from transcricao_whisper import TranscricaoWhisper
    from utils import validar_arquivo_entrada
except ImportError as e:
    print(f"Erro ao importar módulos: {e}")
    print("Execute primeiro: python instalar.py")
    sys.exit(1)


def transcrever_arquivo_simples(arquivo_entrada, arquivo_saida="transcricao.txt", modelo="base"):
    """
    Função simples para transcrever um arquivo.
    
    Args:
        arquivo_entrada: Caminho do arquivo de áudio/vídeo
        arquivo_saida: Caminho do arquivo de texto de saída
        modelo: Modelo Whisper a usar
    """
    
    print(f"Iniciando transcrição...")
    print(f"Arquivo entrada: {arquivo_entrada}")
    print(f"Arquivo saída: {arquivo_saida}")
    print(f"Modelo: {modelo}")
    print("-" * 50)
    
    # Validar arquivo de entrada
    if not validar_arquivo_entrada(arquivo_entrada):
        print(f"Erro: Arquivo '{arquivo_entrada}' não é válido ou não existe.")
        return False
    
    try:
        # Inicializar transcritor
        print("Carregando modelo Whisper...")
        transcritor = TranscricaoWhisper(model_name=modelo)
        
        # Realizar transcrição
        print("Iniciando transcrição...")
        resultado = transcritor.transcrever_arquivo(
            arquivo_entrada,
            verbose=True
        )
        
        # Salvar resultado
        print("Salvando resultado...")
        transcritor.salvar_transcricao(
            resultado,
            arquivo_saida,
            incluir_timestamps=False,
            incluir_metadados=True
        )
        
        print(f"\n✓ Transcrição concluída com sucesso!")
        print(f"📄 Arquivo salvo: {arquivo_saida}")
        print(f"⏱️ Tempo de processamento: {resultado['tempo_processamento_formatado']}")
        print(f"🌍 Idioma detectado: {resultado['idioma_detectado']}")
        print(f"📝 Caracteres transcritos: {len(resultado['texto'])}")
        
        return True
        
    except Exception as e:
        print(f"✗ Erro durante transcrição: {str(e)}")
        return False


def main():
    """Função principal."""
    print("TRANSCRIÇÃO SIMPLES COM WHISPER")
    print("=" * 40)
    
    # Verificar argumentos
    if len(sys.argv) < 2:
        print("Uso: python transcrever_simples.py <arquivo_entrada> [arquivo_saida] [modelo]")
        print("\nExemplos:")
        print("  python transcrever_simples.py audio.mp3")
        print("  python transcrever_simples.py video.mp4 transcricao.txt")
        print("  python transcrever_simples.py audio.wav resultado.txt large")
        print("\nModelos disponíveis: tiny, base, small, medium, large")
        return
    
    # Obter argumentos
    arquivo_entrada = sys.argv[1]
    arquivo_saida = sys.argv[2] if len(sys.argv) > 2 else "transcricao.txt"
    modelo = sys.argv[3] if len(sys.argv) > 3 else "base"
    
    # Executar transcrição
    sucesso = transcrever_arquivo_simples(arquivo_entrada, arquivo_saida, modelo)
    
    if sucesso:
        print("\n" + "=" * 40)
        print("TRANSCRIÇÃO CONCLUÍDA COM SUCESSO!")
        print("=" * 40)
    else:
        print("\n" + "=" * 40)
        print("FALHA NA TRANSCRIÇÃO")
        print("=" * 40)
        sys.exit(1)


if __name__ == "__main__":
    main()
