# 🚀 Agno + FastAPI AI Agents Service

Uma API RESTful assíncrona, robusta e escalável desenvolvida em **Python**, **FastAPI** e **Agno** (antigo Phidata). A aplicação permite criar, gerenciar e expor Agentes de IA autônomos com suporte a múltiplos provedores (OpenAI, Gemini, Groq, Ollama) e streaming de respostas em tempo real via Server-Sent Events (SSE).

## Diretriz operacional

- O Agno deve ser aproveitado como camada nativa de gestão dos agentes.
- Se o agente não souber como prosseguir, o padrão é encaminhar para intervenção humana.
- Respostas devem ser objetivas, claras e orientadas à execução.
- Ambiguidade relevante exige esclarecimento antes da ação.
- Tarefas sensíveis exigem confirmação explícita.

---

## 🛠️ Tecnologias Utilizadas

- **FastAPI**: Framework web moderno de alto desempenho para construir APIs RESTful com validação Pydantic.
- **Agno**: Framework de Agentes de IA avançado (anteriormente conhecido como Phidata), focado em performance, multimodalidade e ferramental (Tools/RAG).
- **Uvicorn**: Servidor ASGI ultrarrápido para execução da aplicação.
- **DuckDuckGo Tools**: Ferramenta integrada de busca na web para pesquisas em tempo real sem necessidade de chaves extras.
- **Pydantic & Pydantic-Settings**: Validação de dados, tipagem estática e gerenciamento de variáveis de ambiente.

---

## 📁 Estrutura do Projeto

```
agno-fastapi-service/
├── app/
│   ├── __init__.py
│   ├── main.py              # Ponto de entrada do FastAPI e configurações de middleware/CORS
│   ├── config.py            # Configurações globais e leitura do .env
│   ├── agents/
│   │   ├── __init__.py
│   │   └── factory.py       # Fábrica de Agentes Agno (Assistente, Web Search, Múltiplos LLMs)
│   ├── api/
│   │   ├── __init__.py
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── health.py    # Endpoint de verificação de saúde da aplicação
│   │       └── chat.py      # Endpoints REST e Streaming (SSE) para interagir com Agentes
│   └── models/
│       ├── __init__.py
│       └── schemas.py       # Schemas Pydantic de requisição e resposta
├── .env.example             # Exemplo de configuração de variáveis de ambiente
├── requirements.txt         # Dependências do projeto
├── run.sh                   # Script para execução rápida do servidor
└── README.md                # Documentação detalhada
```

---

## ⚙️ Instalação e Configuração

### 1. Clonar ou Acessar a Pasta do Projeto
```bash
cd /home/nader/agno-fastapi-service
```

### 2. Configurar o Ambiente Virtual
O ambiente virtual já foi gerado na pasta `.venv`. Se preferir recriar:
```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configurar Variáveis de Ambiente (`.env`)
Copie o arquivo `.env.example` para `.env` e defina suas chaves de API:

```bash
cp .env.example .env
```

Edite o arquivo `.env` com suas credenciais:
```env
OPENAI_API_KEY=sk-proj-sua-chave-aqui
GEMINI_API_KEY=sua-chave-gemini-aqui
GROQ_API_KEY=gsk_sua-chave-groq-aqui

DEFAULT_MODEL_PROVIDER=openai
DEFAULT_MODEL_NAME=gpt-4o-mini
```

---

## 🏃 Executando a API

Para iniciar o servidor de desenvolvimento com *Hot Reload*:

```bash
./run.sh
```

Ou diretamente via `uvicorn`:
```bash
./.venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

A API estará rodando em `http://localhost:8000`.

---

## 📖 Documentação da API (Swagger UI)

Acesse a documentação interativa gerada automaticamente pelo FastAPI:
- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 🔌 Endpoints Principais

### 1. Status de Saúde (`GET /api/v1/health`)
Verifica se a aplicação está ativa.

**Exemplo cURL:**
```bash
curl -X GET http://localhost:8000/api/v1/health
```

---

### 2. Chat Síncrono (`POST /api/v1/chat`)
Envia uma mensagem para o Agente de IA e recebe a resposta completa em formato JSON.

**Parâmetros do Body (JSON):**
- `message` (*string*, obrigatório): Pergunta ou comando para o agente.
- `agent_type` (*string*, opcional): `"assistant"` (padrão) ou `"web_search"`.
- `provider` (*string*, opcional): `"openai"`, `"google"`, `"groq"`, `"ollama"`.
- `model_name` (*string*, opcional): Nome específico do modelo (ex: `"gpt-4o-mini"`, `"gemini-2.5-flash"`).

**Exemplo cURL (Agente Assistente):**
```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Quais são as 3 principais vantagens do FastAPI?",
    "agent_type": "assistant",
    "provider": "openai",
    "model_name": "gpt-4o-mini"
  }'
```

**Exemplo cURL (Agente com Pesquisa na Web):**
```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Quais foram as últimas novidades sobre o framework Agno?",
    "agent_type": "web_search"
  }'
```

---

### 3. Chat em Streaming SSE (`POST /api/v1/chat/stream`)
Recebe a resposta do Agente de IA em tempo real conforme ela é gerada pelo modelo (Server-Sent Events).

**Exemplo cURL:**
```bash
curl -N -X POST http://localhost:8000/api/v1/chat/stream \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Escreva um poema sobre programação e inteligência artificial.",
    "agent_type": "assistant"
  }'
```

---

## 💻 Exemplo de Integração em JavaScript / Frontend

```javascript
async function streamAgentResponse(prompt) {
  const response = await fetch("http://localhost:8000/api/v1/chat/stream", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      message: prompt,
      agent_type: "assistant"
    })
  });

  const reader = response.body.getReader();
  const decoder = new TextDecoder();

  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    
    const chunk = decoder.decode(value);
    const lines = chunk.split("\n\n");
    
    for (const line of lines) {
      if (line.startsWith("data: ")) {
        const data = line.replace("data: ", "").trim();
        if (data === "[DONE]") return;
        try {
          const parsed = JSON.parse(data);
          if (parsed.content) {
            process.stdout.write(parsed.content);
          }
        } catch (e) {}
      }
    }
  }
}

streamAgentResponse("Explique a arquitetura do Agno.");
```

---

## 💡 Como Adicionar Novos Agentes e Ferramentas

Para adicionar novos tipos de agentes ou integrar ferramentas como Bancos de Dados Vetoriais, SQL ou APIs customizadas, edite o arquivo `app/agents/factory.py`:

```python
from agno.agent import Agent
from agno.tools.duckduckgo import DuckDuckGoTools

# Adicione seu novo agente aqui
def create_custom_agent(model):
    return Agent(
        name="CustomAgent",
        model=model,
        instructions=["Instruções customizadas do seu agente..."],
        markdown=True
    )
```
