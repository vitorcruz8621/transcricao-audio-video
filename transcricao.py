#!/usr/bin/env python3
"""
Script principal para transcrição de áudio e vídeo usando OpenAI Whisper.
"""

import sys
import os
from pathlib import Path
from typing import Optional

import click
from tqdm import tqdm

from transcricao_whisper import TranscricaoWhisper
from utils import (
    obter_arquivos_suportados, 
    criar_diretorio_saida, 
    obter_nome_arquivo_saida,
    validar_arquivo_entrada
)


@click.command()
@click.option('--input', '-i', 'entrada', required=True, 
              help='Arquivo de entrada ou diretório com arquivos de áudio/vídeo')
@click.option('--output', '-o', 'saida', required=True,
              help='Arquivo de saída ou diretório para salvar transcrições')
@click.option('--model', '-m', 'modelo', default='base',
              type=click.Choice(['tiny', 'base', 'small', 'medium', 'large']),
              help='Modelo Whisper a ser usado (padrão: base)')
@click.option('--language', '-l', 'idioma', default=None,
              help='Código do idioma (ex: pt, en, es) ou deixe vazio para auto-detect')
@click.option('--timestamps', '-t', 'incluir_timestamps', is_flag=True,
              help='Incluir timestamps na transcrição')
@click.option('--no-metadata', 'sem_metadados', is_flag=True,
              help='Não incluir metadados nos arquivos de saída')
@click.option('--temperature', 'temperatura', default=0.0, type=float,
              help='Temperatura para sampling (0.0-1.0, padrão: 0.0)')
@click.option('--device', 'dispositivo', default=None,
              type=click.Choice(['cpu', 'cuda']),
              help='Dispositivo para processamento (padrão: auto-detect)')
@click.option('--verbose', '-v', 'verbose', is_flag=True,
              help='Mostrar informações detalhadas durante processamento')
def main(entrada, saida, modelo, idioma, incluir_timestamps, sem_metadados, 
         temperatura, dispositivo, verbose):
    """
    Transcreve arquivos de áudio e vídeo para texto usando OpenAI Whisper.
    
    Exemplos:
    
    \b
    # Transcrever um único arquivo
    python transcricao.py -i audio.mp3 -o transcricao.txt
    
    \b
    # Transcrever todos os arquivos de um diretório
    python transcricao.py -i ./audios/ -o ./transcricoes/
    
    \b
    # Usar modelo mais preciso com timestamps
    python transcricao.py -i video.mp4 -o resultado.txt -m large -t
    """
    
    try:
        # Verificar se entrada é arquivo ou diretório
        entrada_path = Path(entrada)
        
        if not entrada_path.exists():
            click.echo(f"Erro: Entrada '{entrada}' não encontrada.", err=True)
            sys.exit(1)
        
        # Inicializar transcritor
        if verbose:
            click.echo(f"Inicializando transcritor com modelo '{modelo}'...")
        
        transcritor = TranscricaoWhisper(
            model_name=modelo,
            device=dispositivo
        )
        
        # Processar arquivo único
        if entrada_path.is_file():
            processar_arquivo_unico(
                transcritor, entrada, saida, idioma, incluir_timestamps,
                sem_metadados, temperatura, verbose
            )
        
        # Processar diretório
        elif entrada_path.is_dir():
            processar_diretorio(
                transcritor, entrada, saida, idioma, incluir_timestamps,
                sem_metadados, temperatura, verbose
            )
        
        else:
            click.echo("Erro: Entrada deve ser um arquivo ou diretório.", err=True)
            sys.exit(1)
            
    except Exception as e:
        click.echo(f"Erro: {str(e)}", err=True)
        sys.exit(1)


def processar_arquivo_unico(transcritor, entrada, saida, idioma, incluir_timestamps,
                          sem_metadados, temperatura, verbose):
    """Processa um único arquivo de áudio/vídeo."""
    
    if not validar_arquivo_entrada(entrada):
        raise ValueError(f"Arquivo '{entrada}' não é válido ou não é suportado")
    
    if verbose:
        click.echo(f"Processando arquivo: {entrada}")
    
    # Realizar transcrição
    resultado = transcritor.transcrever_arquivo(
        entrada, 
        idioma=idioma,
        temperatura=temperatura,
        verbose=verbose
    )
    
    # Salvar resultado
    transcritor.salvar_transcricao(
        resultado, 
        saida,
        incluir_timestamps=incluir_timestamps,
        incluir_metadados=not sem_metadados
    )
    
    click.echo(f"✓ Transcrição concluída: {saida}")


def processar_diretorio(transcritor, entrada, saida, idioma, incluir_timestamps,
                       sem_metadados, temperatura, verbose):
    """Processa todos os arquivos de um diretório."""
    
    # Obter lista de arquivos suportados
    try:
        arquivos = obter_arquivos_suportados(entrada)
    except FileNotFoundError as e:
        raise ValueError(str(e))
    
    if not arquivos:
        click.echo(f"Nenhum arquivo de áudio/vídeo encontrado em: {entrada}")
        return
    
    # Criar diretório de saída
    criar_diretorio_saida(saida)
    
    click.echo(f"Encontrados {len(arquivos)} arquivos para processar")
    
    # Processar cada arquivo
    sucesso = 0
    erros = 0
    
    with tqdm(arquivos, desc="Processando arquivos") as pbar:
        for arquivo in pbar:
            try:
                pbar.set_description(f"Processando: {arquivo.name}")
                
                # Gerar nome do arquivo de saída
                arquivo_saida = obter_nome_arquivo_saida(arquivo, saida)
                
                # Realizar transcrição
                resultado = transcritor.transcrever_arquivo(
                    arquivo,
                    idioma=idioma,
                    temperatura=temperatura,
                    verbose=verbose
                )
                
                # Salvar resultado
                transcritor.salvar_transcricao(
                    resultado,
                    arquivo_saida,
                    incluir_timestamps=incluir_timestamps,
                    incluir_metadados=not sem_metadados
                )
                
                sucesso += 1
                
                if verbose:
                    click.echo(f"✓ {arquivo.name} → {Path(arquivo_saida).name}")
                    
            except Exception as e:
                erros += 1
                click.echo(f"✗ Erro ao processar {arquivo.name}: {str(e)}", err=True)
                continue
    
    # Resumo final
    click.echo(f"\nProcessamento concluído:")
    click.echo(f"  ✓ Sucessos: {sucesso}")
    click.echo(f"  ✗ Erros: {erros}")
    click.echo(f"  📁 Transcrições salvas em: {saida}")


@click.command()
@click.option('--model', '-m', 'modelo', default='base',
              type=click.Choice(['tiny', 'base', 'small', 'medium', 'large']),
              help='Modelo a ser testado')
def testar_modelo(modelo):
    """Testa se o modelo Whisper está funcionando corretamente."""
    
    try:
        click.echo(f"Testando modelo '{modelo}'...")
        
        transcritor = TranscricaoWhisper(model_name=modelo)
        info = transcritor.obter_info_modelo()
        
        click.echo("✓ Modelo carregado com sucesso!")
        click.echo(f"  Nome: {info['nome']}")
        click.echo(f"  Dispositivo: {info['dispositivo']}")
        click.echo(f"  Modelos disponíveis: {', '.join(info['modelos_disponiveis'])}")
        
    except Exception as e:
        click.echo(f"✗ Erro ao testar modelo: {str(e)}", err=True)
        sys.exit(1)


if __name__ == '__main__':
    main()
