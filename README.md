# Transcrição de Áudio e Vídeo com OpenAI Whisper

Este projeto utiliza o OpenAI Whisper para transcrever arquivos de áudio e vídeo para texto.

## Instalação

1. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Instale o FFmpeg:**
   - Windows: Baixe de https://ffmpeg.org/download.html ou use: `winget install ffmpeg`
   - Linux: `sudo apt update && sudo apt install ffmpeg`
   - macOS: `brew install ffmpeg`

## Uso

### Transcrição de um único arquivo
```bash
python transcrever_simples.py --input "audios/Dr.Bruno_Zylbergeld_-_Microbioma_Intestinal_na_Infância.mp3.mp3" --output "Dr.Bruno_Zylbergeld_-_Microbioma_Intestinal_na_Infância_cmd.txt"
```

### Transcrição de múltiplos arquivos
```bash
python transcricao.py --input "pasta/audios/" --output "pasta/transcricoes/"
```

### Opções disponíveis
```bash
python transcricao.py --help
```

## Formatos suportados

- **Áudio:** mp3, wav, flac, aac, ogg, m4a
- **Vídeo:** mp4, avi, mov, mkv, webm, flv

## Modelos disponíveis

- `tiny`: Mais rápido, menos preciso
- `base`: Equilíbrio entre velocidade e precisão
- `small`: Boa precisão, velocidade moderada
- `medium`: Alta precisão, mais lento
- `large`: Máxima precisão, mais lento

## Exemplo de uso

```python
from transcricao_whisper import TranscricaoWhisper

# Criar instância do transcritor
transcritor = TranscricaoWhisper(model_name="base")

# Transcrever arquivo
resultado = transcritor.transcrever_arquivo("audio.mp3")
print(resultado)
```

## Estrutura do projeto

```
transcricao-audio-video/
├── transcricao.py           # Script principal CLI
├── transcricao_whisper.py   # Classe para transcrição
├── utils.py                 # Funções utilitárias
├── requirements.txt         # Dependências
├── README.md               # Este arquivo
└── exemplos/               # Arquivos de exemplo
```
