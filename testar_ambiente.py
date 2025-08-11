#!/usr/bin/env python3
"""
Script de teste para verificar se o ambiente está configurado corretamente.
"""

import sys
import os
from pathlib import Path

def teste_importacoes():
    """Testa se todas as bibliotecas necessárias estão instaladas."""
    print("Testando importações...")
    
    try:
        import whisper
        print("✓ OpenAI Whisper importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar Whisper: {e}")
        return False
    
    try:
        import torch
        print(f"✓ PyTorch importado com sucesso (versão: {torch.__version__})")
    except ImportError as e:
        print(f"✗ Erro ao importar PyTorch: {e}")
        return False
    
    try:
        import click
        print("✓ Click importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar Click: {e}")
        return False
    
    try:
        import tqdm
        print("✓ TQDM importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar TQDM: {e}")
        return False
    
    try:
        import ffmpeg
        print("✓ FFmpeg-python importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar FFmpeg-python: {e}")
        return False
    
    return True


def teste_modulos_locais():
    """Testa se os módulos locais estão funcionando."""
    print("\nTestando módulos locais...")
    
    try:
        from utils import verificar_ffmpeg, obter_info_arquivo
        print("✓ Módulo utils importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar utils: {e}")
        return False
    
    try:
        from transcricao_whisper import TranscricaoWhisper
        print("✓ Módulo transcricao_whisper importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar transcricao_whisper: {e}")
        return False
    
    try:
        from config import MODELO_PADRAO, MODELOS_INFO
        print("✓ Módulo config importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar config: {e}")
        return False
    
    return True


def teste_ffmpeg():
    """Testa se o FFmpeg está disponível."""
    print("\nTestando FFmpeg...")
    
    try:
        from utils import verificar_ffmpeg
        
        if verificar_ffmpeg():
            print("✓ FFmpeg está instalado e disponível")
            return True
        else:
            print("✗ FFmpeg não está instalado")
            print("  Instale o FFmpeg para continuar:")
            print("  Windows: winget install ffmpeg")
            print("  Linux: sudo apt install ffmpeg")
            print("  macOS: brew install ffmpeg")
            return False
    except Exception as e:
        print(f"✗ Erro ao verificar FFmpeg: {e}")
        return False


def teste_modelo_whisper():
    """Testa se consegue carregar um modelo Whisper."""
    print("\nTestando carregamento do modelo Whisper...")
    
    try:
        from transcricao_whisper import TranscricaoWhisper
        
        print("Carregando modelo 'tiny' (mais rápido para teste)...")
        transcritor = TranscricaoWhisper(model_name="tiny")
        
        info = transcritor.obter_info_modelo()
        print(f"✓ Modelo '{info['nome']}' carregado com sucesso")
        print(f"  Dispositivo: {info['dispositivo']}")
        
        return True
        
    except Exception as e:
        print(f"✗ Erro ao carregar modelo: {e}")
        return False


def teste_estrutura_projeto():
    """Verifica se a estrutura do projeto está correta."""
    print("\nVerificando estrutura do projeto...")
    
    arquivos_necessarios = [
        "transcricao.py",
        "transcrever_simples.py",
        "transcricao_whisper.py",
        "utils.py",
        "config.py",
        "requirements.txt",
        "README.md",
        "COMO_USAR.md"
    ]
    
    todos_ok = True
    for arquivo in arquivos_necessarios:
        if Path(arquivo).exists():
            print(f"✓ {arquivo}")
        else:
            print(f"✗ {arquivo} não encontrado")
            todos_ok = False
    
    # Verificar diretórios
    diretorios = ["exemplos"]
    for diretorio in diretorios:
        if Path(diretorio).exists():
            print(f"✓ {diretorio}/")
        else:
            print(f"✗ {diretorio}/ não encontrado")
            todos_ok = False
    
    return todos_ok


def mostrar_informacoes_sistema():
    """Mostra informações sobre o sistema."""
    print("\nInformações do sistema:")
    print(f"Python: {sys.version}")
    print(f"Plataforma: {sys.platform}")
    print(f"Diretório atual: {os.getcwd()}")
    
    try:
        import torch
        print(f"PyTorch: {torch.__version__}")
        print(f"CUDA disponível: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print(f"Dispositivos CUDA: {torch.cuda.device_count()}")
    except:
        pass


def main():
    """Função principal do teste."""
    print("TESTE DE CONFIGURAÇÃO DO AMBIENTE")
    print("=" * 50)
    
    mostrar_informacoes_sistema()
    
    # Executar testes
    testes = [
        ("Importações", teste_importacoes),
        ("Módulos locais", teste_modulos_locais),
        ("FFmpeg", teste_ffmpeg),
        ("Estrutura do projeto", teste_estrutura_projeto),
        ("Modelo Whisper", teste_modelo_whisper),
    ]
    
    resultados = []
    
    for nome, teste_func in testes:
        print(f"\n{'-' * 20} {nome} {'-' * 20}")
        resultado = teste_func()
        resultados.append((nome, resultado))
    
    # Resumo final
    print("\n" + "=" * 50)
    print("RESUMO DOS TESTES")
    print("=" * 50)
    
    todos_ok = True
    for nome, resultado in resultados:
        status = "✓ PASSOU" if resultado else "✗ FALHOU"
        print(f"{nome}: {status}")
        if not resultado:
            todos_ok = False
    
    if todos_ok:
        print("\n🎉 TODOS OS TESTES PASSARAM!")
        print("O ambiente está configurado corretamente.")
        print("\nPróximos passos:")
        print("1. Coloque um arquivo de áudio/vídeo na pasta atual")
        print("2. Execute: python transcrever_simples.py seu_arquivo.mp3")
    else:
        print("\n❌ ALGUNS TESTES FALHARAM")
        print("Verifique os erros acima e corrija os problemas.")
        print("Execute: python instalar.py para tentar corrigir automaticamente")


if __name__ == "__main__":
    main()
