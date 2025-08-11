import os
import shutil
from pathlib import Path
from typing import List, Optional, Union

def verificar_ffmpeg() -> bool:
    """Verifica se o FFmpeg está instalado no sistema."""
    return shutil.which("ffmpeg") is not None

def obter_arquivos_suportados(diretorio: str) -> List[Path]:
    """
    Obtém lista de arquivos de áudio e vídeo suportados em um diretório.
    
    Args:
        diretorio: Caminho para o diretório
        
    Returns:
        Lista de caminhos para arquivos suportados
    """
    formatos_suportados = {
        # Áudio
        '.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a', '.wma',
        # Vídeo
        '.mp4', '.avi', '.mov', '.mkv', '.webm', '.flv', '.wmv', '.m4v'
    }
    
    diretorio_path = Path(diretorio)
    if not diretorio_path.exists():
        raise FileNotFoundError(f"Diretório não encontrado: {diretorio}")
    
    arquivos = []
    for arquivo in diretorio_path.iterdir():
        if arquivo.is_file() and arquivo.suffix.lower() in formatos_suportados:
            arquivos.append(arquivo)
    
    return sorted(arquivos)

def criar_diretorio_saida(caminho: str) -> None:
    """
    Cria diretório de saída se não existir.
    
    Args:
        caminho: Caminho para o diretório
    """
    Path(caminho).mkdir(parents=True, exist_ok=True)

def obter_nome_arquivo_saida(arquivo_entrada: Union[str, Path], diretorio_saida: str) -> str:
    """
    Gera nome do arquivo de saída baseado no arquivo de entrada.
    
    Args:
        arquivo_entrada: Caminho do arquivo de entrada
        diretorio_saida: Diretório de saída
        
    Returns:
        Caminho completo do arquivo de saída
    """
    arquivo_entrada = Path(arquivo_entrada)
    nome_base = arquivo_entrada.stem
    return os.path.join(diretorio_saida, f"{nome_base}.txt")

def formatar_tempo(segundos: float) -> str:
    """
    Formata tempo em segundos para formato legível.
    
    Args:
        segundos: Tempo em segundos
        
    Returns:
        Tempo formatado (ex: "2m 30s")
    """
    if segundos < 60:
        return f"{segundos:.1f}s"
    elif segundos < 3600:
        minutos = int(segundos // 60)
        segundos_restantes = segundos % 60
        return f"{minutos}m {segundos_restantes:.1f}s"
    else:
        horas = int(segundos // 3600)
        minutos = int((segundos % 3600) // 60)
        segundos_restantes = segundos % 60
        return f"{horas}h {minutos}m {segundos_restantes:.1f}s"

def validar_arquivo_entrada(arquivo: str) -> bool:
    """
    Valida se o arquivo de entrada existe e é suportado.
    
    Args:
        arquivo: Caminho do arquivo
        
    Returns:
        True se válido, False caso contrário
    """
    arquivo_path = Path(arquivo)
    
    if not arquivo_path.exists():
        return False
    
    if not arquivo_path.is_file():
        return False
    
    formatos_suportados = {
        '.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a', '.wma',
        '.mp4', '.avi', '.mov', '.mkv', '.webm', '.flv', '.wmv', '.m4v'
    }
    
    return arquivo_path.suffix.lower() in formatos_suportados

def obter_info_arquivo(arquivo: str) -> dict:
    """
    Obtém informações básicas sobre o arquivo.
    
    Args:
        arquivo: Caminho do arquivo
        
    Returns:
        Dicionário com informações do arquivo
    """
    arquivo_path = Path(arquivo)
    
    if not arquivo_path.exists():
        return {}
    
    stats = arquivo_path.stat()
    
    return {
        'nome': arquivo_path.name,
        'tamanho': stats.st_size,
        'tamanho_mb': stats.st_size / (1024 * 1024),
        'extensao': arquivo_path.suffix.lower(),
        'caminho_absoluto': str(arquivo_path.absolute())
    }
