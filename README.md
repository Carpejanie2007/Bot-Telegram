🤖 Bot do Telegram com Gemini

Um bot do Telegram que recebe mensagens de texto, envia para a API do Google Gemini e devolve a resposta na conversa. Feito em Python, conversando direto com a API do Telegram via requests (sem bibliotecas de bot), como projeto de estudo.

✨ Como funciona
Pessoa manda mensagem no Telegram
        ↓
O bot busca mensagens novas (getUpdates, long polling)
        ↓
O texto é enviado ao Gemini
        ↓
A resposta volta para a pessoa (sendMessage)
Polling: o bot pergunta ao Telegram, em loop, se há mensagens novas.
Retry: se o Gemini falhar (ex.: erro 503 por sobrecarga), o bot tenta de novo até 3 vezes, esperando um pouco mais a cada tentativa.
Mensagem amigável: se todas as tentativas falharem, a pessoa recebe um aviso em vez de ficar sem resposta.
🧰 Tecnologias
Python 3.9+
requests para chamar a API do Telegram
google-genai para chamar o Gemini
python-dotenv para ler as chaves do arquivo .env
📋 Pré-requisitos
Token do Telegram: no Telegram, converse com o @BotFather, envie /newbot e siga os passos. Ele devolve um token.
Chave da API do Gemini: crie em Google AI Studio (opção Get API key).
🚀 Como rodar

1. Clone o repositório e entre na pasta

bash
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd SEU_REPOSITORIO

2. Crie e ative um ambiente virtual

bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / Mac
source venv/bin/activate

3. Instale as dependências

bash
pip install requests python-dotenv google-genai

4. Crie o arquivo .env na raiz do projeto:

TELEGRAM_TOKEN=seu_token_do_botfather
GEMINI_API_KEY=sua_chave_do_gemini

Sem aspas e sem espaços em volta do =.

5. Execute o bot

bash
python bot_telegram_gemini.py

Abra seu bot no Telegram, mande uma mensagem e pronto. Para parar, use Ctrl+C.

🔒 Segurança
Nunca suba o .env para o GitHub. Crie um .gitignore com:
  .env
  venv/
O token do Telegram faz parte da URL das requisições, então nunca imprima a URL no terminal nem compartilhe logs com ela.
Se um token vazar, gere outro com /revoke no @BotFather.
⚙️ Configuração do modelo

O modelo usado fica na função perguntar_gemini:

python
model="gemini-3.5-flash-lite"

Os modelos do Gemini são aposentados com o tempo. Se aparecer um erro 404 NOT_FOUND, consulte a lista de modelos e troque o nome.

⚠️ Limitações
O bot não guarda o histórico da conversa: cada mensagem é enviada sozinha ao Gemini.
Atende uma mensagem por vez (o loop é sequencial), o que serve bem para uso pessoal ou de poucos usuários.
Só responde mensagens de texto.
🗺️ Próximos passos
 Guardar o histórico por usuário para o bot lembrar do contexto
 Comandos como /start e /ajuda
 Migrar para a biblioteca python-telegram-bot (handlers assíncronos)
 Modelo reserva (fallback) quando o principal estiver sobrecarregado
 Deploy em um servidor para rodar 24h
📄 Licença

Projeto de estudo. Use e modifique à vontade.
