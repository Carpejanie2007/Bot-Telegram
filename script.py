import os       
import time    
import requests  
from dotenv import load_dotenv  
from google import genai       
  
# override=True: se a variável já existir no sistema, o .env manda.
load_dotenv(override=True)
 

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
 

client = genai.Client(api_key=GEMINI_KEY)
 
# Guarda o ID da última mensagem já processada. Serve para o Telegram
# não nos entregar a mesma mensagem de novo. Começa vazio (None).
ultimo_update_id = None
 
# Toda chamada à API do Telegram segue este formato:
#   https://api.telegram.org/bot<TOKEN>/<método>
# Aqui montamos só a parte fixa. O método (getUpdates, sendMessage)
# é adicionado depois.
BASE_URL = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}"
 
# ATENÇÃO: não imprima a BASE_URL! Ela contém o token, e quem ver
# o terminal (ou um print dele) consegue controlar seu bot.
 
 
# ---------------------------------------------------------------
# FUNÇÕES
# ---------------------------------------------------------------
 
def responder_telegram(chat_id, texto):
    """Envia uma mensagem de texto para uma conversa do Telegram."""
    url = f"{BASE_URL}/sendMessage"
 
    # chat_id = para qual conversa enviar; text = o que enviar.
    payload = {"chat_id": chat_id, "text": texto}
 
    # POST = "estou enviando dados". json=payload converte o dicionário
    # em JSON automaticamente.
    res = requests.post(url, json=payload, timeout=30)
 
    # 200 = deu certo. Qualquer outro código é um problema, então
    # mostramos o motivo que o Telegram devolveu.
    if res.status_code != 200:
        print("Erro do Telegram:", res.text)
 
 
def perguntar_gemini(texto, tentativas=3):
    """Envia o texto ao Gemini e devolve a resposta.
 
    Se der erro (ex: 503, servidor sobrecarregado), espera um pouco
    e tenta de novo. Isso se chama retry.
    """
    for i in range(tentativas):  # i = 0, 1, 2
        try:
            resposta = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=texto,
            )
            # .text é o texto da resposta. return encerra a função
            # na hora, então não tenta de novo se já deu certo.
            return resposta.text
        except Exception as e:
            print(f"Tentativa {i + 1} falhou: {e}")
            # Espera cada vez mais: 2s, depois 4s, depois 6s.
            time.sleep(2 * (i + 1))
 
    # Só chega aqui se as 3 tentativas falharam. Devolvemos uma
    # mensagem amigável para a pessoa nunca ficar sem resposta.
    return "Estou sobrecarregado agora, tenta de novo em instantes! 🙏"
 
 
# ---------------------------------------------------------------
# LOOP PRINCIPAL
# ---------------------------------------------------------------
 
print("Bot rodando... (Ctrl+C para parar)")
 
while True:  # repete para sempre: é isso que mantém o bot vivo
    # timeout=20 no Telegram = long polling: o servidor segura a
    # conexão até 20s esperando mensagem nova, em vez de responder
    # "nada" na hora. Evita ficar perguntando sem parar.
    params = {"timeout": 20}
 
    # offset = "só me mande mensagens a partir deste ID". Assim as
    # mensagens antigas já tratadas não voltam.
    if ultimo_update_id:
        params["offset"] = ultimo_update_id
 
    # O try/except garante que um erro não derruba o bot inteiro:
    # ele mostra o erro e volta para o começo do while.
    try:
        # GET = "estou pedindo dados". O timeout=30 do requests é uma
        # trava de segurança (maior que os 20s do Telegram) para o
        # programa não ficar preso se a internet cair.
        response = requests.get(
            f"{BASE_URL}/getUpdates", params=params, timeout=30
        ).json()
 
        # "ok" é True quando o Telegram aceitou o pedido, e "result"
        # é a lista de mensagens novas (vazia se não houver nenhuma).
        if response.get("ok") and response.get("result"):
 
            # Cada item da lista é um "update" (um evento novo).
            for update in response["result"]:
 
                # Guarda o ID + 1: na próxima rodada pedimos só o
                # que vier DEPOIS deste.
                ultimo_update_id = update["update_id"] + 1
 
                # Nem todo update é texto (pode ser foto, sticker,
                # etc.). Só seguimos se tiver "message" e "text".
                if "message" in update and "text" in update["message"]:
                    chat_id = update["message"]["chat"]["id"]  # quem mandou
                    ultima_mensagem = update["message"]["text"]  # o que mandou
                    print("Recebido:", ultima_mensagem)
 
                    # Manda o texto ao Gemini e pega a resposta.
                    resposta_ia = perguntar_gemini(ultima_mensagem)
                    print("IA respondeu:", resposta_ia)
 
                    # Devolve a resposta para a mesma conversa.
                    responder_telegram(chat_id, resposta_ia)
 
    except Exception as e:
        print(f"Ocorreu um erro no loop: {e}")
        # Pausa curta para não encher o terminal de erros em
        # sequência se a internet estiver fora do ar.
        time.sleep(3)