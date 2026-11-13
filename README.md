# Bot do Telegram com Gemini
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-Bot%20API-26A5E4?logo=telegram&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?logo=google&logoColor=white)
![Status](https://img.shields.io/badge/status-projeto%20de%20estudo-orange)

Um bot do Telegram que recebe mensagens de texto, envia para a API do **Google Gemini** e devolve a resposta na conversa.
Feito em Python, falando **direto com a API HTTP do Telegram via `requests`** (sem bibliotecas de bot). A ideia é entender o que acontece por baixo dos panos antes de partir para frameworks.

## Sumário
- [Funcionalidades](#funcionalidades)
- [Como funciona](#como-funciona)
- [Tecnologias](#tecnologias)
- [Pré-requisitos](#pré-requisitos)
- [Instalação e execução](#instalação-e-execução)
- [Configuração](#configuração)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Segurança](#segurança)
- [Solução de problemas](#solução-de-problemas)
- [Limitações](#limitações)
- [Próximos passos](#próximos-passos)
- [Licença](#licença)

## Funcionalidades
- Responde mensagens de texto usando o Gemini
- **Long polling** com `getUpdates`, sem precisar de servidor público ou webhook
- **Retry com espera progressiva**: se o Gemini falhar (ex.: erro 503 por sobrecarga), o bot tenta de novo até 3 vezes
- **Mensagem amigável** de erro quando todas as tentativas falham, para ninguém ficar sem resposta
- Chaves guardadas em arquivo `.env`, fora do código

## Como funciona
```text
Pessoa manda mensagem no Telegram
              |
              v
O bot busca mensagens novas  (getUpdates, long polling)
              |
              v
O texto é enviado ao Gemini  (google-genai)
              |
              v
A resposta volta para a pessoa  (sendMessage)
```
| Etapa | O que acontece |
| **Polling** | O bot pergunta ao Telegram, em loop, se há mensagens novas |
| **Geração** | O texto recebido é enviado ao Gemini, que gera a resposta |
| **Retry** | Em caso de falha, até 3 tentativas, esperando um pouco mais a cada uma |
| **Aviso de erro** | Se tudo falhar, a pessoa recebe um aviso em vez de silêncio |

## Tecnologias
| Biblioteca | Para que serve |
| [Python 3.9+](https://www.python.org/) | Linguagem |
| [`requests`](https://pypi.org/project/requests/) | Chamadas à API do Telegram |
| [`google-genai`](https://pypi.org/project/google-genai/) | Chamadas ao Gemini |
| [`python-dotenv`](https://pypi.org/project/python-dotenv/) | Leitura das chaves do `.env` |

## Pré-requisitos
1. **Token do Telegram**: no Telegram, converse com o [@BotFather](https://t.me/BotFather), envie `/newbot` e siga os passos. Ele devolve um token.
2. **Chave da API do Gemini**: crie no [Google AI Studio](https://aistudio.google.com/) (opção **Get API key**).

## Instalação e execução
### Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd SEU_REPOSITORIO
```

### Crie e ative um ambiente virtual
```bash
python -m venv venv
```

```bash
# Windows
venv\Scripts\activate

# Linux / Mac
source venv/bin/activate
```

### Instale as dependências
```bash
pip install requests python-dotenv google-genai
```

### Configure as chaves
Crie um arquivo `.env` na raiz do projeto:

```env
TELEGRAM_TOKEN=seu_token_do_botfather
GEMINI_API_KEY=sua_chave_do_gemini
```

> **Atenção:** sem aspas e sem espaços em volta do `=`.

### Execute o bot
```bash
python bot_telegram_gemini.py
```
Abra seu bot no Telegram, mande uma mensagem e pronto. Para parar, use `Ctrl+C`.

## Configuração

### Variáveis de ambiente
| Variável | Obrigatória | Descrição |
| `TELEGRAM_TOKEN` | Sim | Token gerado pelo @BotFather |
| `GEMINI_API_KEY` | Sim | Chave da API criada no Google AI Studio |

### Modelo do Gemini
O modelo usado fica na função `perguntar_gemini`:

```python
model="gemini-3.5-flash-lite"
```

Os modelos do Gemini são aposentados com o tempo. Se aparecer um erro `404 NOT_FOUND`, consulte a [lista de modelos](https://ai.google.dev/gemini-api/docs/models) e troque o nome.

## Estrutura do projeto
```text
.
├── bot_telegram_gemini.py   # Código do bot
├── .env                     # Suas chaves (NÃO sobe para o GitHub)
├── .gitignore               # Ignora .env e venv/
└── README.md
```

## Segurança
- **Nunca suba o `.env` para o GitHub.** Crie um `.gitignore` com:

  ```gitignore
  .env
  venv/
  __pycache__/
  ```
- O token do Telegram faz parte da URL das requisições, então **nunca imprima a URL no terminal** nem compartilhe logs que a contenham.
- Se um token vazar, gere outro com `/revoke` no @BotFather.
- Se a chave do Gemini vazar, apague-a e crie outra no Google AI Studio.

## Solução de problemas
| Sintoma | Causa provável | O que fazer |
| `404 NOT_FOUND` do Gemini | Modelo aposentado ou nome errado | Troque o valor de `model` por um da lista atual |
| `503` do Gemini | Modelo sobrecarregado | O bot já tenta 3 vezes; se persistir, tente mais tarde |
| `401 Unauthorized` do Telegram | Token inválido ou com aspas/espaços no `.env` | Confira o `.env` e o token no @BotFather |
| Bot não responde nada | Script parado ou outra instância usando o mesmo token | Verifique se o script está rodando e se há só uma instância ativa |
| Variável vem como `None` | `.env` fora da raiz ou mal formatado | Coloque o `.env` na pasta onde roda o script |

## Limitações
- **Sem histórico:** cada mensagem é enviada sozinha ao Gemini, então o bot não lembra do contexto.
- **Uma mensagem por vez:** o loop é sequencial, o que serve bem para uso pessoal ou de poucos usuários.
- **Só texto:** imagens, áudios e outros tipos de mensagem não são tratados.

## Próximos passos
- [ ] Guardar o histórico por usuário para o bot lembrar do contexto
- [ ] Comandos como `/start` e `/ajuda`
- [ ] Migrar para a biblioteca `python-telegram-bot` (handlers assíncronos)
- [ ] Modelo reserva (fallback) quando o principal estiver sobrecarregado
- [ ] Deploy em um servidor para rodar 24h

## Licença
Projeto de estudo. Use e modifique à vontade.