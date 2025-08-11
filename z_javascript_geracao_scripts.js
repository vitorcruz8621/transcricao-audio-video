/**
 * 🎵 Gera script FFmpeg para segmentação de áudio
 * @param {number} numeroAula - Número da aula (ex: 13)
 * @param {Object} duracao - Duração total da aula
 * @param {number} duracao.horas - Horas (ex: 7)
 * @param {number} duracao.minutos - Minutos (ex: 34)
 * @param {number} duracao.segundos - Segundos (ex: 31)
 * @returns {string} Script FFmpeg completo para execução em sequência
 */
function gerarScriptSegmentacao(numeroAula, duracao) {
    const { horas, minutos, segundos } = duracao;
    
    // Converter duração total para segundos
    const duracaoTotalSegundos = (horas * 3600) + (minutos * 60) + segundos;
    
    // Duração de cada segmento: 30m10s = 1810 segundos
    const duracaoSegmentoSegundos = 30 * 60 + 10; // 1810 segundos
    
    // Calcular número de segmentos
    const numeroSegmentos = Math.ceil(duracaoTotalSegundos / duracaoSegmentoSegundos);
    
    let scripts = [];
    
    for (let i = 0; i < numeroSegmentos; i++) {
        // Calcular tempo de início (com interseção de 10s)
        const inicioSegundos = i * 30 * 60; // A cada 30 minutos exatos
        
        // Calcular duração do segmento atual
        const tempoRestante = duracaoTotalSegundos - inicioSegundos;
        const duracaoAtual = Math.min(duracaoSegmentoSegundos, tempoRestante);
        
        // Converter para formato HH:MM:SS
        const inicioFormatado = segundosParaHMS(inicioSegundos);
        const duracaoFormatada = segundosParaHMS(duracaoAtual);
        
        // Gerar nome do arquivo
        const fimSegundos = inicioSegundos + duracaoAtual;
        const fimFormatado = segundosParaHMS(fimSegundos);
        const nomeArquivo = `${numeroAula}_-_${inicioFormatado.replace(/:/g, 'h').replace(/h(\d{2})h/, 'h$1m').replace(/h(\d{2})$/, 'h$1m')}${fimFormatado.replace(/:/g, 'h').replace(/h(\d{2})h/, 'h$1m').replace(/h(\d{2})$/, 'h$1m')}.mp3`;
        
        // Formatar nome do arquivo corretamente
        const nomeCorreto = formatarNomeArquivo(numeroAula, inicioSegundos, fimSegundos);
        
        // Gerar comando FFmpeg
        const comando = `ffmpeg -i "${numeroAula}_-_aula_completa.mp3" -ss ${inicioFormatado} -t ${duracaoFormatada} -c copy "${nomeCorreto}"`;
        
        scripts.push(comando);
    }
    
    // Juntar todos os comandos com ';'
    return scripts.join('; ');
}

/**
 * 🎤 Gera script Python para transcrição de áudio
 * @param {number} numeroAula - Número da aula (ex: 13)
 * @param {Object} duracao - Duração total da aula
 * @param {number} duracao.horas - Horas (ex: 7)
 * @param {number} duracao.minutos - Minutos (ex: 34)
 * @param {number} duracao.segundos - Segundos (ex: 31)
 * @returns {string} Script Python completo para execução em sequência
 */
function gerarScriptTranscricao(numeroAula, duracao) {
    const { horas, minutos, segundos } = duracao;
    
    // Converter duração total para segundos
    const duracaoTotalSegundos = (horas * 3600) + (minutos * 60) + segundos;
    
    // Duração de cada segmento: 30m10s = 1810 segundos
    const duracaoSegmentoSegundos = 30 * 60 + 10;
    
    // Calcular número de segmentos
    const numeroSegmentos = Math.ceil(duracaoTotalSegundos / duracaoSegmentoSegundos);
    
    let scripts = [];
    
    for (let i = 0; i < numeroSegmentos; i++) {
        // Calcular tempo de início
        const inicioSegundos = i * 30 * 60;
        
        // Calcular duração do segmento atual
        const tempoRestante = duracaoTotalSegundos - inicioSegundos;
        const duracaoAtual = Math.min(duracaoSegmentoSegundos, tempoRestante);
        
        // Calcular fim do segmento
        const fimSegundos = inicioSegundos + duracaoAtual;
        
        // Gerar nome do arquivo (sem extensão para transcrição)
        const nomeArquivoMp3 = formatarNomeArquivo(numeroAula, inicioSegundos, fimSegundos);
        const nomeArquivoTxt = nomeArquivoMp3.replace('.mp3', '.txt');
        
        // Gerar comando Python
        const comando = `python transcricao.py -i "audios/${nomeArquivoMp3}" -o "transcricoes/${nomeArquivoTxt}" -m medium -l pt -t -v`;
        
        scripts.push(comando);
    }
    
    // Juntar todos os comandos com ;
    return scripts.join('; ');
}

/**
 * 🕐 Converte segundos para formato HH:MM:SS
 * @param {number} segundos - Número de segundos
 * @returns {string} Tempo formatado como HH:MM:SS
 */
function segundosParaHMS(segundos) {
    const h = Math.floor(segundos / 3600);
    const m = Math.floor((segundos % 3600) / 60);
    const s = segundos % 60;
    
    return `${h.toString().padStart(2, '0')}:${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`;
}

/**
 * 📝 Formata nome do arquivo seguindo o padrão estabelecido
 * @param {number} numeroAula - Número da aula
 * @param {number} inicioSegundos - Início em segundos
 * @param {number} fimSegundos - Fim em segundos
 * @returns {string} Nome do arquivo formatado
 */
function formatarNomeArquivo(numeroAula, inicioSegundos, fimSegundos) {
    const inicioHMS = segundosParaHMS(inicioSegundos);
    const fimHMS = segundosParaHMS(fimSegundos);
    
    // Converter HH:MM:SS para formato XXhYYmZZs
    const inicioFormatado = inicioHMS.replace(/(\d{2}):(\d{2}):(\d{2})/, '$1h$2m$3s');
    const fimFormatado = fimHMS.replace(/(\d{2}):(\d{2}):(\d{2})/, '$1h$2m$3s');
    
    return `${numeroAula}_-_${inicioFormatado}_${fimFormatado}.mp3`;
}

/**
 * 🎯 Função principal para gerar ambos os scripts
 * @param {number} numeroAula - Número da aula
 * @param {Object} duracao - Duração da aula
 * @returns {Object} Objeto contendo ambos os scripts
 */
function gerarTodosScripts(numeroAula, duracao) {
    const scriptSegmentacao = gerarScriptSegmentacao(numeroAula, duracao);
    const scriptTranscricao = gerarScriptTranscricao(numeroAula, duracao);
    
    return {
        segmentacao: scriptSegmentacao,
        transcricao: scriptTranscricao,
        info: {
            aula: numeroAula,
            duracao: `${duracao.horas}h${duracao.minutos}m${duracao.segundos}s`,
            numeroSegmentos: Math.ceil(((duracao.horas * 3600) + (duracao.minutos * 60) + duracao.segundos) / (30 * 60 + 10))
        }
    };
}

// 🧪 EXEMPLOS DE USO:

// Exemplo 1: Aula 13 com 7h34m31s
console.log("🎵 AULA 13 - Duração: 7h34m31s");
console.log("=" .repeat(80));

const aula13 = gerarTodosScripts(13, { horas: 7, minutos: 34, segundos: 31 });

console.log("📊 INFORMAÇÕES:");
console.log(`- Aula: ${aula13.info.aula}`);
console.log(`- Duração: ${aula13.info.duracao}`);
console.log(`- Segmentos: ${aula13.info.numeroSegmentos}`);
console.log();

console.log("🔧 SCRIPT DE SEGMENTAÇÃO (FFmpeg):");
console.log(aula13.segmentacao);
console.log();

console.log("🎤 SCRIPT DE TRANSCRIÇÃO (Python):");
console.log(aula13.transcricao);
console.log();

// Exemplo 2: Aula 12 com 7h42m10s (para comparação)
console.log("🎵 AULA 12 - Duração: 7h42m10s");
console.log("=" .repeat(80));

const aula12 = gerarTodosScripts(12, { horas: 7, minutos: 42, segundos: 10 });

console.log("📊 INFORMAÇÕES:");
console.log(`- Aula: ${aula12.info.aula}`);
console.log(`- Duração: ${aula12.info.duracao}`);
console.log(`- Segmentos: ${aula12.info.numeroSegmentos}`);
console.log();

console.log("🔧 SCRIPT DE SEGMENTAÇÃO (FFmpeg):");
console.log(aula12.segmentacao);
console.log();

console.log("🎤 SCRIPT DE TRANSCRIÇÃO (Python):");
console.log(aula12.transcricao);

// 💡 FUNÇÃO DE AJUDA PARA COPIAR SCRIPTS
function copiarScripts(numeroAula, duracao) {
    const scripts = gerarTodosScripts(numeroAula, duracao);
    
    console.log(`
# 🎵 AULA ${numeroAula} - Segmentação de áudio em sequência
${scripts.segmentacao}

# 🎤 AULA ${numeroAula} - Transcrições em sequência  
${scripts.transcricao}
    `);
    
    return scripts;
}

// Export para uso em outros arquivos (se necessário)
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        gerarScriptSegmentacao,
        gerarScriptTranscricao,
        gerarTodosScripts,
        copiarScripts
    };
}


// ---------------------------------------------------

// Gerar scripts para aula 13 (7h34m31s)
const resultado = gerarTodosScripts(13, { horas: 7, minutos: 34, segundos: 31 });

// Ver só o script de segmentação
console.log(resultado.segmentacao);

// Ver só o script de transcrição  
console.log(resultado.transcricao);

// Ou usar a função helper
copiarScripts(13, { horas: 7, minutos: 34, segundos: 31 });

// ---------------------------------------------------

// Aula 14 com 6h15m45s
copiarScripts(14, { horas: 6, minutos: 15, segundos: 45 });

// Aula 15 com 8h00m00s  
copiarScripts(15, { horas: 8, minutos: 0, segundos: 0 });