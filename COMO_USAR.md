# Transcrição de Áudio e Vídeo com OpenAI Whisper

## Instalação e Configuração

### 1. Instalar Python e pip
Certifique-se de ter Python 3.8+ instalado:
```bash
python --version
```

### 2. Instalar FFmpeg
**Windows:**
```bash
# Com winget (recomendado)
winget install ffmpeg

# Ou baixar manualmente de: https://ffmpeg.org/download.html
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update && sudo apt install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

### 3. Instalar dependências do projeto
```bash
# Executar o instalador automático
python instalar.py

# Ou instalar manualmente
pip install -r requirements.txt
```

## Como usar

### Método 1: Script simples (recomendado para iniciantes)
```bash
# Transcrever um arquivo
python transcrever_simples.py audio.mp3

# Especificar arquivo de saída
python transcrever_simples.py video.mp4 transcricao.txt

# Usar modelo específico
python transcrever_simples.py audio.wav resultado.txt large
```

### Método 2: Interface de linha de comando completa
```bash
# Transcrever arquivo único
python transcricao.py -i audio.mp3 -o transcricao.txt

# Transcrever com timestamps
python transcricao.py -i video.mp4 -o resultado.txt -t

# Processar pasta inteira
python transcricao.py -i ./audios/ -o ./transcricoes/

# Usar modelo mais preciso
python transcricao.py -i audio.mp3 -o transcricao.txt -m large

# Forçar idioma específico
python transcricao.py -i audio.mp3 -o transcricao.txt -l pt

# Ver todas as opções
python transcricao.py --help
```

### Método 3: Usar como biblioteca Python
```python
from transcricao_whisper import TranscricaoWhisper

# Criar transcritor
transcritor = TranscricaoWhisper(model_name="base")

# Transcrever arquivo
resultado = transcritor.transcrever_arquivo("audio.mp3")

# Salvar resultado
transcritor.salvar_transcricao(resultado, "transcricao.txt")
```

## Exemplos práticos

### Transcrever vídeo do YouTube (após download)
```bash
# 1. Baixar vídeo (use yt-dlp ou similar)
# 2. Transcrever
python transcrever_simples.py video_youtube.mp4 transcricao_youtube.txt
```

### Processar gravação de reunião
```bash
# Usar modelo mais preciso para melhor qualidade
python transcricao.py -i reuniao.mp4 -o reuniao_transcrita.txt -m large -t
```

### Transcrever podcast
```bash
# Processar episódio completo
python transcrever_simples.py podcast_episodio.mp3 podcast_transcrito.txt medium
```

## Modelos disponíveis

| Modelo | Tamanho | Velocidade | Precisão | Uso recomendado |
|--------|---------|------------|----------|-----------------|
| tiny   | 39 MB   | Muito rápido | Baixa | Testes rápidos |
| base   | 74 MB   | Rápido | Boa | Uso geral |
| small  | 244 MB  | Moderado | Boa | Boa qualidade |
| medium | 769 MB  | Lento | Alta | Alta qualidade |
| large  | 1550 MB | Muito lento | Máxima | Máxima precisão |

## Formatos suportados

**Áudio:**
- MP3, WAV, FLAC, AAC, OGG, M4A, WMA

**Vídeo:**
- MP4, AVI, MOV, MKV, WebM, FLV, WMV, M4V

## Resolução de problemas

### Erro: "FFmpeg não encontrado"
- Instale o FFmpeg conforme instruções acima
- Verifique se está no PATH: `ffmpeg -version`

### Erro: "CUDA out of memory"
- Use modelo menor (tiny, base)
- Ou force uso de CPU: `python transcricao.py -i audio.mp3 -o saida.txt --device cpu`

### Transcrição com qualidade ruim
- Use modelo maior (medium, large)
- Certifique-se que o áudio tem boa qualidade
- Especifique o idioma: `-l pt` para português

### Arquivo muito grande
- Divida o arquivo em partes menores
- Use modelo menor para teste inicial
- Considere usar GPU se disponível

## Estrutura do projeto

```
transcricao-audio-video/
├── transcricao.py              # CLI principal
├── transcrever_simples.py      # Script simples
├── transcricao_whisper.py      # Classe principal
├── utils.py                    # Funções utilitárias
├── instalar.py                 # Script de instalação
├── requirements.txt            # Dependências
├── README.md                   # Esta documentação
└── exemplos/                   # Exemplos de uso
    └── exemplo_uso.py          # Exemplos práticos
```

## Dicas de uso

1. **Comece com o modelo 'base'** para testes
2. **Use 'large' apenas quando necessário** (mais lento)
3. **Especifique o idioma** se souber (-l pt)
4. **Processe arquivos grandes em partes** se necessário
5. **Mantenha arquivos organizados** em pastas separadas
