#!/usr/bin/env python3
"""
Demonstração completa do sistema de transcrição com Whisper.
"""

import os
import sys
from pathlib import Path

# Adicionar o diretório atual ao Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from transcricao_whisper import TranscricaoWhisper
from utils import obter_arquivos_suportados, criar_diretorio_saida
from config import MODELOS_INFO, IDIOMAS_SUPORTADOS


def mostrar_informacoes():
    """Mostra informações sobre o sistema de transcrição."""
    print("🎵 SISTEMA DE TRANSCRIÇÃO COM WHISPER")
    print("=" * 50)
    print("Este sistema permite transcrever áudio e vídeo para texto")
    print("usando o modelo OpenAI Whisper.")
    print()
    
    print("📋 MODELOS DISPONÍVEIS:")
    for nome, info in MODELOS_INFO.items():
        print(f"  {nome:8} - {info['tamanho']:8} - {info['uso']}")
    
    print("\n🌍 IDIOMAS SUPORTADOS (principais):")
    principais = ['pt', 'en', 'es', 'fr', 'de', 'it']
    for codigo in principais:
        print(f"  {codigo} - {IDIOMAS_SUPORTADOS[codigo]}")
    
    print("\n📁 FORMATOS SUPORTADOS:")
    print("  Áudio: MP3, WAV, FLAC, AAC, OGG, M4A, WMA")
    print("  Vídeo: MP4, AVI, MOV, MKV, WebM, FLV, WMV, M4V")


def demonstrar_uso_basico():
    """Demonstra o uso básico do sistema."""
    print("\n" + "=" * 50)
    print("DEMONSTRAÇÃO DE USO BÁSICO")
    print("=" * 50)
    
    print("\n1. TRANSCRIÇÃO DE UM ARQUIVO:")
    print("   python transcrever_simples.py arquivo.mp3")
    print("   python transcrever_simples.py video.mp4 transcricao.txt")
    print("   python transcrever_simples.py audio.wav resultado.txt large")
    
    print("\n2. INTERFACE COMPLETA:")
    print("   python transcricao.py -i audio.mp3 -o transcricao.txt")
    print("   python transcricao.py -i video.mp4 -o resultado.txt -m large")
    print("   python transcricao.py -i audios/ -o transcricoes/ -t")
    
    print("\n3. OPÇÕES AVANÇADAS:")
    print("   python transcricao.py -i audio.mp3 -o saida.txt -l pt -t")
    print("   python transcricao.py -i video.mp4 -o saida.txt --device cpu")
    print("   python transcricao.py -i pasta/ -o saida/ -m medium -v")


def demonstrar_uso_programatico():
    """Demonstra o uso programático (como biblioteca)."""
    print("\n" + "=" * 50)
    print("DEMONSTRAÇÃO DE USO PROGRAMÁTICO")
    print("=" * 50)
    
    codigo_exemplo = '''
# Exemplo 1: Transcrição básica
from transcricao_whisper import TranscricaoWhisper

transcritor = TranscricaoWhisper(model_name="base")
resultado = transcritor.transcrever_arquivo("audio.mp3")
print(resultado['texto'])

# Exemplo 2: Salvar com timestamps
transcritor.salvar_transcricao(
    resultado, 
    "transcricao.txt",
    incluir_timestamps=True
)

# Exemplo 3: Configurações avançadas
transcritor = TranscricaoWhisper(
    model_name="large",
    device="cpu"
)

resultado = transcritor.transcrever_arquivo(
    "audio.mp3",
    idioma="pt",
    temperatura=0.2,
    verbose=True
)
'''
    
    print("Código de exemplo:")
    print(codigo_exemplo)


def verificar_arquivos_teste():
    """Verifica se existem arquivos de teste disponíveis."""
    print("\n" + "=" * 50)
    print("VERIFICAÇÃO DE ARQUIVOS DE TESTE")
    print("=" * 50)
    
    # Procurar por arquivos de áudio/vídeo na pasta atual
    pasta_atual = Path(".")
    arquivos_encontrados = []
    
    extensoes_teste = ['.mp3', '.wav', '.mp4', '.avi', '.mov', '.flac', '.m4a']
    
    for arquivo in pasta_atual.iterdir():
        if arquivo.is_file() and arquivo.suffix.lower() in extensoes_teste:
            arquivos_encontrados.append(arquivo)
    
    if arquivos_encontrados:
        print(f"✓ Encontrados {len(arquivos_encontrados)} arquivos de teste:")
        for arquivo in arquivos_encontrados[:5]:  # Mostrar apenas os primeiros 5
            print(f"  - {arquivo.name}")
        
        if len(arquivos_encontrados) > 5:
            print(f"  ... e mais {len(arquivos_encontrados) - 5} arquivos")
        
        # Sugerir teste
        primeiro_arquivo = arquivos_encontrados[0]
        print(f"\n💡 SUGESTÃO DE TESTE:")
        print(f"   python transcrever_simples.py \"{primeiro_arquivo.name}\"")
        
    else:
        print("❌ Nenhum arquivo de áudio/vídeo encontrado na pasta atual.")
        print("\n💡 PARA TESTAR:")
        print("1. Coloque um arquivo de áudio/vídeo nesta pasta")
        print("2. Execute: python transcrever_simples.py seu_arquivo.mp3")
        print("3. Ou baixe um arquivo de teste da internet")


def criar_exemplo_teste():
    """Cria estrutura de exemplo para teste."""
    print("\n" + "=" * 50)
    print("CRIANDO ESTRUTURA DE EXEMPLO")
    print("=" * 50)
    
    try:
        # Criar diretórios
        criar_diretorio_saida("audios")
        criar_diretorio_saida("transcricoes")
        
        # Criar arquivo de instruções
        with open("audios/COLOQUE_SEUS_ARQUIVOS_AQUI.txt", "w", encoding="utf-8") as f:
            f.write("PASTA DE ÁUDIOS E VÍDEOS\n")
            f.write("=" * 30 + "\n\n")
            f.write("Coloque seus arquivos de áudio e vídeo nesta pasta.\n\n")
            f.write("Formatos suportados:\n")
            f.write("• Áudio: MP3, WAV, FLAC, AAC, OGG, M4A, WMA\n")
            f.write("• Vídeo: MP4, AVI, MOV, MKV, WebM, FLV, WMV, M4V\n\n")
            f.write("Exemplos de uso:\n")
            f.write("1. python transcrever_simples.py audios/meuaudio.mp3\n")
            f.write("2. python transcricao.py -i audios/ -o transcricoes/\n")
            f.write("3. python transcricao.py -i audios/video.mp4 -o transcricoes/resultado.txt -m large\n")
        
        print("✓ Diretório 'audios/' criado")
        print("✓ Diretório 'transcricoes/' criado")
        print("✓ Arquivo de instruções criado")
        
    except Exception as e:
        print(f"❌ Erro ao criar estrutura: {e}")


def main():
    """Função principal da demonstração."""
    mostrar_informacoes()
    demonstrar_uso_basico()
    demonstrar_uso_programatico()
    verificar_arquivos_teste()
    criar_exemplo_teste()
    
    print("\n" + "=" * 50)
    print("🎉 SISTEMA PRONTO PARA USO!")
    print("=" * 50)
    
    print("\n🚀 PRÓXIMOS PASSOS:")
    print("1. Coloque um arquivo de áudio/vídeo na pasta 'audios/'")
    print("2. Execute: python transcrever_simples.py audios/seu_arquivo.mp3")
    print("3. Verifique o resultado na pasta 'transcricoes/'")
    
    print("\n📚 DOCUMENTAÇÃO:")
    print("• README.md - Documentação principal")
    print("• COMO_USAR.md - Guia detalhado de uso")
    print("• exemplos/exemplo_uso.py - Exemplos de código")
    
    print("\n🔧 COMANDOS ÚTEIS:")
    print("• python testar_ambiente.py - Verificar instalação")
    print("• python transcricao.py --help - Ver todas as opções")
    print("• python instalar.py - Reinstalar dependências")


if __name__ == "__main__":
    main()
