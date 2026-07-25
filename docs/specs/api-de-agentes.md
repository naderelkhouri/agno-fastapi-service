# SPEC — API de Agentes (`agno-fastapi-service`)

**Última atualização:** 2026-07-25  
**Status:** em consolidação  
**Repositório:** `/home/nader/Documents/agno-fastapi-service`
**Base arquitetural:** `/home/nader/Documents/agno-fastapi-service/docs/architecture/api-de-agentes-architecture.md`

## 1. Objetivo

Construir uma API de agentes de IA em FastAPI, com base no framework Agno, capaz de:

- receber mensagens de usuários via HTTP;
- selecionar o tipo de agente e o provedor de modelo;
- responder em modo síncrono e em streaming;
- suportar busca na web quando necessário;
- manter uma estrutura simples para expansão futura com novos agentes, ferramentas e memória.

## 2. Situação atual do projeto

O serviço já existe e possui uma base funcional com os seguintes elementos:

- FastAPI como camada HTTP;
- Agno como framework de agentes;
- interface nativa do Agno para gestão dos agentes;
- suporte a múltiplos provedores de LLM;
- endpoint de health check;
- endpoint de chat síncrono;
- endpoint de chat em streaming via SSE.

### Endpoints existentes

- `GET /api/v1/health`
- `POST /api/v1/chat`
- `POST /api/v1/chat/stream`

### Tipos de agente atuais

- `assistant`
- `web_search`

### Provedores atuais

- `openai`
- `google` / `gemini`
- `groq`
- `ollama`

## 3. Escopo

### Dentro do escopo

- roteamento de requisições para agentes;
- resposta síncrona;
- resposta em streaming;
- seleção de provedor/modelo por requisição;
- pesquisa na web para consultas atualizadas;
- estrutura pronta para adicionar novos agentes;
- validação de entrada com Pydantic.

### Fora do escopo

- treinamento de modelos;
- persistência de memória avançada sem especificação adicional;
- painel administrativo completo;
- autenticação de usuários finais sem definição específica;
- observabilidade distribuída de nível enterprise sem fase própria;
- integração irrestrita com ferramentas externas sem política de segurança.

## 4. Arquitetura funcional

### Fluxo geral

1. O cliente envia uma mensagem para a API.
2. O `ChatRequest` valida o payload.
3. A fábrica de agentes escolhe o modelo e o tipo de agente.
4. O agente executa a resposta com ou sem ferramentas.
5. A API devolve a resposta final ou um stream SSE.
6. Quando o agente não souber como prosseguir, o fluxo deve ser encaminhado para intervenção humana como padrão.

### Componentes principais

- `app/main.py` — inicialização do FastAPI, CORS e inclusão das rotas;
- `app/config.py` — configuração do projeto e leitura de variáveis de ambiente;
- `app/agents/factory.py` — criação dos agentes e seleção de modelos;
- `app/api/v1/chat.py` — endpoints de chat e streaming;
- `app/api/v1/health.py` — endpoint de saúde;
- `app/models/schemas.py` — schemas de request/response.

## 5. Requisitos funcionais

### RF-01 — Health check

A API deve expor um endpoint de saúde com resposta simples e rápida.

Critério:
- `GET /api/v1/health` retorna status saudável, nome do serviço, versão e timestamp.

### RF-02 — Chat síncrono

A API deve permitir envio de mensagens e retorno completo em JSON.

Critério:
- `POST /api/v1/chat` aceita `message` obrigatório;
- retorna `response`, `agent_type`, `provider`, `model_name` e `session_id`.

### RF-03 — Chat em streaming

A API deve permitir respostas parciais em tempo real via SSE.

Critério:
- `POST /api/v1/chat/stream` envia eventos `data:`;
- finaliza com `[DONE]`;
- erros devem ser serializados no stream quando possível.

### RF-04 — Seleção de agente

A API deve escolher o agente com base no tipo informado.

Critério:
- `assistant` usa um agente padrão;
- `web_search` usa ferramenta de busca na web.

### RF-05 — Seleção de provedor

A API deve permitir escolha de provedor e modelo por requisição ou configuração padrão.

Critério:
- se o cliente não informar provedor/modelo, usar `DEFAULT_MODEL_PROVIDER` e `DEFAULT_MODEL_NAME`.

### RF-06 — Estrutura extensível

A arquitetura deve permitir novos agentes sem reescrever o endpoint principal.

Critério:
- a lógica de criação de agente fica centralizada em `factory.py`.

## 6. Requisitos não funcionais

### RNF-01 — Clareza operacional

O comportamento do serviço deve ser fácil de entender, testar e estender.

### RNF-02 — Baixa fricção de execução

O projeto deve rodar localmente com `uvicorn` e depender de poucas etapas manuais.

### RNF-03 — Segurança básica de configuração

Chaves de API devem ser lidas do ambiente, nunca codificadas como valor fixo no código.

### RNF-04 — Resiliência mínima

Falhas de criação do modelo ou do agente devem retornar erro HTTP adequado.

### RNF-05 — Compatibilidade com frontend e integrações

A API deve expor um contrato simples para consumo por frontends, scripts e outros serviços.

## 7. Contrato atual da API

### `GET /api/v1/health`

Resposta esperada:

```json
{
  "status": "healthy",
  "service": "Agno FastAPI AI Agents API",
  "version": "1.0.0",
  "timestamp": "2026-07-25T00:00:00Z"
}
```

### `POST /api/v1/chat`

Campos principais:

- `message` — string obrigatória;
- `agent_type` — `assistant` ou `web_search`;
- `provider` — `openai`, `google`, `groq`, `ollama`;
- `model_name` — nome do modelo;
- `stream` — flag informativa no schema;
- `user_id` — opcional;
- `session_id` — opcional.

### `POST /api/v1/chat/stream`

Comportamento:

- emite eventos SSE com `data: {...}`;
- cada chunk contém uma parte do conteúdo;
- a finalização é sinalizada por `data: [DONE]`.

## 8. Estratégia de expansão

### Próximos tipos de agente desejáveis

- agente de pesquisa web mais robusto;
- agente de atendimento orientado a base de conhecimento;
- agente com ferramentas de banco de dados;
- agente com memória persistente por sessão;
- agente com execução de workflows internos.

### Próximas capacidades úteis

- registro de sessões;
- memória por usuário;
- autenticação por API key;
- rate limiting;
- logs estruturados;
- tracing de chamadas;
- catálogo de agentes via endpoint `/agents`.

## 9. Regras de segurança

- não expor chaves no código;
- não deixar CORS amplo sem necessidade real;
- validar origem e payload antes de executar ações sensíveis;
- separar agentes com ferramentas de agentes puramente conversacionais;
- revisar os agentes que usam internet ou recursos externos;
- quando o agente não souber como prosseguir, encaminhar para intervenção humana como padrão.

## 10. Critérios de sucesso

O projeto será considerado saudável quando:

- o health check responder consistentemente;
- chat síncrono responder com baixa latência;
- streaming funcionar sem quebrar o contrato SSE;
- novos agentes puderem ser adicionados com baixo impacto;
- a configuração de provedores continuar simples;
- o projeto estiver pronto para evoluir para memória, autenticação e catálogo de agentes.

## 11. Próximos passos recomendados

1. Formalizar o catálogo de agentes desejados.
2. Definir se memória e sessões entram na próxima fase.
3. Revisar a estratégia de autenticação.
4. Padronizar logs e tratamento de erro.
5. Criar testes mínimos para `health`, `chat` e `chat/stream`.
6. Remover quaisquer segredos versionados em arquivos de configuração.

## 12. Observações

Este SPEC descreve o estado atual do serviço e a direção para evolução.  
Se a meta mudar para um agente mais especializado, o próximo documento deve separar:

- contrato de API;
- catálogo de agentes;
- política de ferramentas;
- persistência de memória;
- segurança e autenticação.
