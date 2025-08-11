# Configurações do projeto de transcrição

# Configurações padrão
MODELO_PADRAO = "base"
IDIOMA_PADRAO = None  # Auto-detect
INCLUIR_TIMESTAMPS = False
INCLUIR_METADADOS = True
TEMPERATURA = 0.0
DISPOSITIVO = None  # Auto-detect

# Diretórios padrão
DIRETORIO_ENTRADA = "audios"
DIRETORIO_SAIDA = "transcricoes"

# Formatos suportados
FORMATOS_AUDIO = {'.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a', '.wma'}
FORMATOS_VIDEO = {'.mp4', '.avi', '.mov', '.mkv', '.webm', '.flv', '.wmv', '.m4v'}

# Informações dos modelos
MODELOS_INFO = {
    "tiny": {
        "tamanho": "39 MB",
        "velocidade": "Muito rápido",
        "precisao": "Baixa",
        "uso": "Testes rápidos"
    },
    "base": {
        "tamanho": "74 MB",
        "velocidade": "Rápido",
        "precisao": "Boa",
        "uso": "Uso geral"
    },
    "small": {
        "tamanho": "244 MB",
        "velocidade": "Moderado",
        "precisao": "Boa",
        "uso": "Boa qualidade"
    },
    "medium": {
        "tamanho": "769 MB",
        "velocidade": "Lento",
        "precisao": "Alta",
        "uso": "Alta qualidade"
    },
    "large": {
        "tamanho": "1550 MB",
        "velocidade": "Muito lento",
        "precisao": "Máxima",
        "uso": "Máxima precisão"
    }
}

# Códigos de idioma suportados
IDIOMAS_SUPORTADOS = {
    "pt": "Português",
    "en": "Inglês",
    "es": "Espanhol",
    "fr": "Francês",
    "de": "Alemão",
    "it": "Italiano",
    "ja": "Japonês",
    "ko": "Coreano",
    "zh": "Chinês",
    "ru": "Russo",
    "ar": "Árabe",
    "hi": "Hindi"
}
