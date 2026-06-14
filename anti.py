import string

# ==========================================
# PROJETO: TEXT-DEFENDER (Estilo McAfee para Textos)
# OBJETIVO: Usar NLP para detectar tentativas de golpes (Phishing) em mensagens.
# ==========================================

# 1. Dicionário de 'Assinaturas de Vírus' (Palavras-chave de golpes)
# Em NLP, criar um dicionário de termos com "pesos" é uma técnica clássica 
# para análise de sentimentos ou detecção de spam.
palavras_suspeitas = {
    "urgente": 3,
    "senha": 4,
    "clique aqui": 4,
    "bloqueada": 3,
    "bloqueado": 3,
    "suspensa": 3,
    "pix": 2,
    "banco": 1,
    "vencedor": 3,
    "sorteio": 2,
    "link": 2,
    "atualizar dados": 4
}

def limpar_texto(texto):
    """
    Função responsável por preparar o texto para o algoritmo ler.
    """
    # ETAPA DE NLP 1: Normalização de Texto (Deixar tudo em letras minúsculas)
    # Isso evita que o algoritmo ache que "Senha" e "senha" são palavras diferentes.
    texto_minusculo = texto.lower()
    
    # ETAPA DE NLP 2: Remoção de Ruído (Tirar pontuações como ! ? , .)
    # Facilita a busca exata das palavras.
    texto_limpo = texto_minusculo.translate(str.maketrans('', '', string.punctuation))
    
    return texto_limpo

def escanear_mensagem(mensagem):
    """
    Função principal que analisa a mensagem e calcula o nível de ameaça.
    """
    print("\n[Iniciando varredura de segurança...]")
    
    # Prepara o texto usando a nossa função de limpeza
    texto_processado = limpar_texto(mensagem)
    pontuacao_risco = 0
    ameacas_encontradas = []

    # ETAPA DE NLP 3: Extração de Informação (Buscando padrões no texto)
    for palavra, peso in palavras_suspeitas.items():
        # Verifica se a palavra-chave suspeita está dentro do texto processado
        if palavra in texto_processado:
            pontuacao_risco += peso
            ameacas_encontradas.append(palavra)
            
    # Gera o relatório de segurança com base na pontuação
    print("-" * 30)
    print("RELATÓRIO DE SEGURANÇA:")
    
    if pontuacao_risco == 0:
         print("✅ STATUS: SEGURO. Nenhuma ameaça de golpe detectada.")
    elif pontuacao_risco <= 4:
         print(f"⚠️ STATUS: ATENÇÃO. Risco moderado (Pontuação: {pontuacao_risco}).")
         print(f"-> Termos suspeitos encontrados: {ameacas_encontradas}")
         print("-> Dica: Verifique o remetente antes de responder.")
    else:
         print(f"🚨 STATUS: PERIGO! Alto risco de Phishing/Golpe (Pontuação: {pontuacao_risco}).")
         print(f"-> Termos perigosos encontrados: {ameacas_encontradas}")
         print("-> Dica: NÃO clique em links e apague a mensagem!")
    print("-" * 30)

# ==========================================
# ÁREA DE EXECUÇÃO DO SCRIPT
# ==========================================
print("Bem-vindo ao Text-Defender!")
print("Cole o e-mail, SMS ou mensagem do WhatsApp suspeita abaixo para escanear.")

# Pede para o usuário digitar/colar a mensagem (Automatizando o problema rotineiro)
mensagem_usuario = input("\nMensagem: ")

# Roda o antivírus de texto
escanear_mensagem(mensagem_usuario)