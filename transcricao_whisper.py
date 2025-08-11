import os
import time
from pathlib import Path
from typing import Optional, Union, Dict, Any

import whisper
from tqdm import tqdm

from utils import verificar_ffmpeg, obter_info_arquivo, formatar_tempo


class TranscricaoWhisper:
    """
    Classe para transcrição de áudio e vídeo usando OpenAI Whisper.
    """
    
    MODELOS_DISPONIVEIS = ["tiny", "base", "small", "medium", "large"]
    
    def __init__(self, model_name: str = "base", device: Optional[str] = None):
        """
        Inicializa o transcritor Whisper.
        
        Args:
            model_name: Nome do modelo Whisper ('tiny', 'base', 'small', 'medium', 'large')
            device: Dispositivo para processamento ('cpu', 'cuda', None para auto-detect)
        """
        if model_name not in self.MODELOS_DISPONIVEIS:
            raise ValueError(f"Modelo '{model_name}' não suportado. Disponíveis: {self.MODELOS_DISPONIVEIS}")
        
        if not verificar_ffmpeg():
            raise RuntimeError("FFmpeg não encontrado. Instale o FFmpeg para continuar.")
        
        self.model_name = model_name
        self.device = device
        self.model = None
        
        print(f"Inicializando transcritor com modelo '{model_name}'...")
        self._carregar_modelo()
        
    def _carregar_modelo(self) -> None:
        """Carrega o modelo Whisper."""
        try:
            self.model = whisper.load_model(self.model_name, device=self.device)
            print(f"Modelo '{self.model_name}' carregado com sucesso!")
        except Exception as e:
            raise RuntimeError(f"Erro ao carregar modelo: {str(e)}")
    
    def transcrever_arquivo(self, 
                          arquivo_entrada: Union[str, Path], 
                          idioma: Optional[str] = None,
                          temperatura: float = 0.0,
                          verbose: bool = False) -> Dict[str, Any]:
        """
        Transcreve um único arquivo de áudio ou vídeo.
        
        Args:
            arquivo_entrada: Caminho do arquivo de entrada
            idioma: Código do idioma (ex: 'pt', 'en', 'es') ou None para auto-detect
            temperatura: Temperatura para sampling (0.0 = determinístico, 1.0 = aleatório)
            verbose: Se True, mostra progresso detalhado
            
        Returns:
            Dicionário com resultado da transcrição
        """
        arquivo_entrada = Path(arquivo_entrada)
        
        if not arquivo_entrada.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {arquivo_entrada}")
        
        # Obter informações do arquivo
        info_arquivo = obter_info_arquivo(str(arquivo_entrada))
        
        if verbose:
            print(f"\nProcessando arquivo: {info_arquivo['nome']}")
            print(f"Tamanho: {info_arquivo['tamanho_mb']:.2f} MB")
            print(f"Extensão: {info_arquivo['extensao']}")
        
        # Iniciar transcrição
        inicio = time.time()
        
        try:
            # Configurar opções de transcrição
            opcoes = {
                "fp16": False,  # Usar FP32 para melhor compatibilidade
                "temperature": temperatura,
            }
            
            if idioma:
                opcoes["language"] = idioma
            
            # Realizar transcrição
            if verbose:
                print("Iniciando transcrição...")
            
            resultado = self.model.transcribe(str(arquivo_entrada), **opcoes)
            
            fim = time.time()
            tempo_processamento = fim - inicio
            
            # Preparar resultado
            resultado_formatado = {
                "texto": resultado["text"].strip(),
                "idioma_detectado": resultado.get("language", "desconhecido"),
                "segmentos": resultado.get("segments", []),
                "arquivo_original": str(arquivo_entrada),
                "tempo_processamento": tempo_processamento,
                "tempo_processamento_formatado": formatar_tempo(tempo_processamento),
                "modelo_usado": self.model_name,
                "info_arquivo": info_arquivo
            }
            
            if verbose:
                print(f"Transcrição concluída em {formatar_tempo(tempo_processamento)}")
                print(f"Idioma detectado: {resultado_formatado['idioma_detectado']}")
                print(f"Texto transcrito: {len(resultado_formatado['texto'])} caracteres")
            
            return resultado_formatado
            
        except Exception as e:
            raise RuntimeError(f"Erro durante transcrição: {str(e)}")
    
    def transcrever_com_timestamps(self, 
                                 arquivo_entrada: Union[str, Path],
                                 idioma: Optional[str] = None) -> str:
        """
        Transcreve arquivo incluindo timestamps para cada segmento.
        
        Args:
            arquivo_entrada: Caminho do arquivo de entrada
            idioma: Código do idioma ou None para auto-detect
            
        Returns:
            Texto formatado com timestamps
        """
        resultado = self.transcrever_arquivo(arquivo_entrada, idioma=idioma)
        
        texto_com_timestamps = []
        
        for segmento in resultado["segmentos"]:
            inicio = segmento["start"]
            fim = segmento["end"]
            texto = segmento["text"].strip()
            
            # Formatar timestamp
            inicio_formatado = self._formatar_timestamp(inicio)
            fim_formatado = self._formatar_timestamp(fim)
            
            texto_com_timestamps.append(f"[{inicio_formatado} --> {fim_formatado}] {texto}")
        
        return "\n".join(texto_com_timestamps)
    
    def _formatar_timestamp(self, segundos: float) -> str:
        """
        Formata timestamp em formato SRT (HH:MM:SS,mmm).
        
        Args:
            segundos: Tempo em segundos
            
        Returns:
            Timestamp formatado
        """
        horas = int(segundos // 3600)
        minutos = int((segundos % 3600) // 60)
        segundos_restantes = segundos % 60
        
        return f"{horas:02d}:{minutos:02d}:{segundos_restantes:06.3f}"
    
    def salvar_transcricao(self, 
                         resultado: Dict[str, Any], 
                         arquivo_saida: Union[str, Path],
                         incluir_timestamps: bool = False,
                         incluir_metadados: bool = True) -> None:
        """
        Salva resultado da transcrição em arquivo de texto.
        
        Args:
            resultado: Resultado da transcrição
            arquivo_saida: Caminho do arquivo de saída
            incluir_timestamps: Se True, inclui timestamps
            incluir_metadados: Se True, inclui metadados no início do arquivo
        """
        arquivo_saida = Path(arquivo_saida)
        
        # Criar diretório se não existir
        arquivo_saida.parent.mkdir(parents=True, exist_ok=True)
        
        with open(arquivo_saida, 'w', encoding='utf-8') as f:
            # Escrever metadados
            if incluir_metadados:
                f.write(f"# Transcrição - {resultado['info_arquivo']['nome']}\n")
                f.write(f"# Modelo: {resultado['modelo_usado']}\n")
                f.write(f"# Idioma: {resultado['idioma_detectado']}\n")
                f.write(f"# Tempo de processamento: {resultado['tempo_processamento_formatado']}\n")
                f.write(f"# Arquivo original: {resultado['arquivo_original']}\n")
                f.write("-" * 50 + "\n\n")
            
            # Escrever texto transcrito
            if incluir_timestamps and resultado['segmentos']:
                # Texto com timestamps
                for segmento in resultado['segmentos']:
                    inicio = self._formatar_timestamp(segmento['start'])
                    fim = self._formatar_timestamp(segmento['end'])
                    texto = segmento['text'].strip()
                    f.write(f"[{inicio} --> {fim}] {texto}\n")
            else:
                # Texto simples
                f.write(resultado['texto'])
        
        print(f"Transcrição salva em: {arquivo_saida}")
    
    def obter_info_modelo(self) -> Dict[str, Any]:
        """
        Obtém informações sobre o modelo carregado.
        
        Returns:
            Dicionário com informações do modelo
        """
        return {
            "nome": self.model_name,
            "dispositivo": str(self.device) if self.device else "auto",
            "modelos_disponiveis": self.MODELOS_DISPONIVEIS,
        }
