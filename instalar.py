#!/usr/bin/env python3
"""
Script para instalar e configurar o ambiente de transcrição.
"""

import subprocess
import sys
import os
import shutil
from pathlib import Path


def verificar_python():
    """Verifica se o Python está instalado."""
    try:
        version = sys.version_info
        if version.major >= 3 and version.minor >= 8:
            print(f"✓ Python {version.major}.{version.minor}.{version.micro} detectado")
            return True
        else:
            print(f"✗ Python {version.major}.{version.minor} detectado, mas é necessário Python 3.8+")
            return False
    except:
        print("✗ Python não detectado")
        return False


def verificar_pip():
    """Verifica se o pip está instalado."""
    try:
        subprocess.run([sys.executable, "-m", "pip", "--version"], 
                      check=True, capture_output=True)
        print("✓ pip está instalado")
        return True
    except:
        print("✗ pip não está instalado")
        return False


def verificar_ffmpeg():
    """Verifica se o FFmpeg está instalado."""
    if shutil.which("ffmpeg") is not None:
        print("✓ FFmpeg está instalado")
        return True
    else:
        print("✗ FFmpeg não está instalado")
        return False


def instalar_dependencias():
    """Instala as dependências Python."""
    print("\nInstalando dependências Python...")
    
    try:
        # Atualizar pip
        subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pip"],
                      check=True)
        
        # Instalar dependências
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
                      check=True)
        
        print("✓ Dependências instaladas com sucesso!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"✗ Erro ao instalar dependências: {e}")
        return False


def mostrar_instrucoes_ffmpeg():
    """Mostra instruções para instalar o FFmpeg."""
    print("\n" + "="*50)
    print("INSTRUÇÕES PARA INSTALAR O FFMPEG")
    print("="*50)
    
    print("\nWindows:")
    print("1. Opção 1 - Winget (recomendado):")
    print("   winget install ffmpeg")
    print("\n2. Opção 2 - Download manual:")
    print("   - Acesse: https://ffmpeg.org/download.html")
    print("   - Baixe a versão para Windows")
    print("   - Extraia e adicione ao PATH do sistema")
    
    print("\nLinux (Ubuntu/Debian):")
    print("   sudo apt update && sudo apt install ffmpeg")
    
    print("\nLinux (CentOS/RHEL):")
    print("   sudo yum install ffmpeg")
    
    print("\nmacOS:")
    print("   brew install ffmpeg")
    
    print("\nApós instalar o FFmpeg, execute este script novamente.")


def testar_instalacao():
    """Testa se a instalação está funcionando."""
    print("\nTestando instalação...")
    
    try:
        # Importar bibliotecas principais
        import whisper
        import torch
        import click
        
        print("✓ Todas as bibliotecas importadas com sucesso")
        
        # Testar carregamento do modelo
        print("Testando carregamento do modelo tiny...")
        model = whisper.load_model("tiny")
        print("✓ Modelo carregado com sucesso")
        
        return True
        
    except ImportError as e:
        print(f"✗ Erro ao importar biblioteca: {e}")
        return False
    except Exception as e:
        print(f"✗ Erro durante teste: {e}")
        return False


def criar_estrutura_exemplo():
    """Cria estrutura de exemplo para testes."""
    print("\nCriando estrutura de exemplo...")
    
    try:
        # Criar diretórios
        os.makedirs("audios", exist_ok=True)
        os.makedirs("transcricoes", exist_ok=True)
        
        # Criar arquivo de exemplo
        with open("audios/README.md", "w", encoding="utf-8") as f:
            f.write("# Pasta de Áudios\n\n")
            f.write("Coloque seus arquivos de áudio e vídeo aqui para transcrição.\n\n")
            f.write("Formatos suportados:\n")
            f.write("- Áudio: mp3, wav, flac, aac, ogg, m4a, wma\n")
            f.write("- Vídeo: mp4, avi, mov, mkv, webm, flv, wmv, m4v\n")
        
        with open("transcricoes/README.md", "w", encoding="utf-8") as f:
            f.write("# Pasta de Transcrições\n\n")
            f.write("As transcrições geradas serão salvas nesta pasta.\n")
        
        print("✓ Estrutura de exemplo criada")
        return True
        
    except Exception as e:
        print(f"✗ Erro ao criar estrutura: {e}")
        return False


def main():
    """Função principal do instalador."""
    print("INSTALADOR DO AMBIENTE DE TRANSCRIÇÃO")
    print("="*50)
    
    # Verificar pré-requisitos
    if not verificar_python():
        print("\nInstale Python 3.8+ e execute novamente.")
        sys.exit(1)
    
    if not verificar_pip():
        print("\nInstale pip e execute novamente.")
        sys.exit(1)
    
    ffmpeg_ok = verificar_ffmpeg()
    
    # Instalar dependências
    if not instalar_dependencias():
        sys.exit(1)
    
    # Testar instalação
    if not testar_instalacao():
        print("\nAlgo deu errado durante a instalação.")
        sys.exit(1)
    
    # Criar estrutura de exemplo
    criar_estrutura_exemplo()
    
    print("\n" + "="*50)
    print("INSTALAÇÃO CONCLUÍDA!")
    print("="*50)
    
    if not ffmpeg_ok:
        mostrar_instrucoes_ffmpeg()
    else:
        print("\n✓ Ambiente completamente configurado!")
        print("\nPróximos passos:")
        print("1. Coloque arquivos de áudio/vídeo na pasta 'audios/'")
        print("2. Execute: python transcricao.py -i audios/seu_arquivo.mp3 -o transcricao.txt")
        print("3. Ou use: python transcricao.py --help para ver todas as opções")


if __name__ == "__main__":
    main()
