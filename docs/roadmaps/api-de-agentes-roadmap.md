# Roadmap — API de Agentes (`agno-fastapi-service`)

**Última atualização:** 2026-07-25  
**Base:** SPEC em `/home/nader/Documents/agno-fastapi-service/docs/specs/api-de-agentes.md`
**Base arquitetural:** `/home/nader/Documents/agno-fastapi-service/docs/architecture/api-de-agentes-architecture.md`

> Roadmap de evolução da API de agentes em FastAPI + Agno, saindo da base funcional atual para uma plataforma mais completa, segura e extensível.

## Visão geral

O projeto já possui uma primeira versão operante com:

- `GET /api/v1/health`
- `POST /api/v1/chat`
- `POST /api/v1/chat/stream`
- agentes `assistant` e `web_search`
- suporte a múltiplos provedores

Este roadmap organiza a evolução em fases pequenas, com prioridades claras e critérios de aceite simples.

## Fase 0 — Baseline e governança

**Prioridade:** P0  
**Objetivo:** consolidar a base atual e evitar regressão.

### Entregas

- [ ] confirmar o estado atual dos endpoints existentes;
- [ ] revisar variáveis de ambiente e remover segredos versionados;
- [ ] padronizar o arquivo `.env.example`;
- [ ] documentar a forma oficial de execução local;
- [ ] definir a branch/base oficial do projeto;
- [ ] aproveitar a interface nativa do Agno para gestão dos agentes.

### Critério de aceite

- O serviço sobe localmente de forma previsível e a configuração sensível está fora do código.

## Fase 1 — Contrato da API e validação

**Prioridade:** P0  
**Objetivo:** estabilizar request/response e erros.

### Entregas

- [ ] revisar `ChatRequest`, `ChatResponse` e `HealthResponse`;
- [ ] formalizar casos de erro para falhas de modelo, provedor ou streaming;
- [ ] padronizar códigos HTTP para entrada inválida e falhas internas;
- [ ] garantir compatibilidade entre chat síncrono e streaming;
- [ ] adicionar exemplos de payload no README.

### Critério de aceite

- O contrato da API está claro, documentado e previsível para clientes externos.

## Fase 2 — Catálogo de agentes

**Prioridade:** P1  
**Objetivo:** expandir os tipos de agente sem quebrar o endpoint principal.

### Entregas

- [ ] listar oficialmente os agentes suportados;
- [ ] separar prompts/instruções por tipo de agente;
- [ ] criar um ponto único para registrar novos agentes;
- [ ] definir quando cada agente deve ser usado;
- [ ] aproveitar a interface nativa do Agno para gestão dos agentes;
- [ ] preparar um agente orientado a base de conhecimento;

### Critério de aceite

- Novos agentes podem ser adicionados com impacto mínimo no resto do código.

## Fase 3 — Memória e sessões

**Prioridade:** P1  
**Objetivo:** permitir contexto persistente por usuário ou conversa.

### Entregas

- [ ] definir se a persistência será por sessão, por usuário ou ambas;
- [ ] especificar o armazenamento de histórico;
- [ ] criar contrato para sessão no `ChatRequest`;
- [ ] registrar metadados mínimos da conversa;
- [ ] documentar política de retenção.

### Critério de aceite

- A API consegue continuar conversas sem perder o contexto básico.

## Fase 4 — Autenticação e segurança operacional

**Prioridade:** P0/P1  
**Objetivo:** proteger a API para uso real.

### Entregas

- [ ] definir estratégia de autenticação por API key ou token;
- [ ] aplicar CORS restritivo conforme ambiente;
- [ ] adicionar rate limiting;
- [ ] validar origem e payload para rotas sensíveis;
- [ ] revisar proteção de segredos e logs.

### Critério de aceite

- O serviço não fica aberto demais e passa a ter barreiras mínimas contra abuso.

## Fase 5 — Ferramentas e capacidades dos agentes

**Prioridade:** P1  
**Objetivo:** ampliar o poder dos agentes com segurança.

### Entregas

- [ ] inventariar ferramentas permitidas;
- [ ] separar ferramentas por tipo de agente;
- [ ] documentar acesso à web e limites de uso;
- [ ] preparar suporte para futuras ferramentas de banco de dados;
- [ ] definir política para ferramentas destrutivas ou externas.

### Critério de aceite

- Cada agente usa apenas as ferramentas apropriadas para sua função.

## Fase 6 — Observabilidade e operação

**Prioridade:** P1  
**Objetivo:** tornar o serviço fácil de operar e depurar.

### Entregas

- [ ] logs estruturados por requisição;
- [ ] correlação por `session_id` ou `user_id` quando existir;
- [ ] métricas mínimas de erro e latência;
- [ ] health check mais informativo, se necessário;
- [ ] checklist de troubleshooting.

### Critério de aceite

- É possível entender falhas e desempenho sem abrir o código toda vez.

## Fase 7 — Testes e qualidade

**Prioridade:** P0/P1  
**Objetivo:** proteger a base contra regressões.

### Entregas

- [ ] testes para `health`;
- [ ] testes para `chat` síncrono;
- [ ] testes para `chat/stream`;
- [ ] testes para escolha de modelo/provedor;
- [ ] testes para falhas de agente e de streaming;
- [ ] documentação mínima de execução de testes.

### Critério de aceite

- Mudanças importantes podem ser validadas automaticamente.

## Fase 8 — Documentação e evolução do produto

**Prioridade:** P2  
**Objetivo:** deixar o serviço fácil de adotar e evoluir.

### Entregas

- [ ] README atualizado com arquitetura real;
- [ ] exemplos de uso por agente;
- [ ] exemplos de integração externa;
- [ ] especificação do catálogo de agentes;
- [ ] decisão sobre próximo passo: memória, ferramentas ou autenticação avançada.

### Critério de aceite

- Outro dev consegue entender o projeto e continuar a evolução sem adivinhação.

## Ordem sugerida de execução

1. Fechar baseline e segurança de configuração.
2. Estabilizar contrato da API.
3. Definir o catálogo de agentes.
4. Introduzir memória/sessões.
5. Endurecer autenticação e rate limiting.
6. Formalizar ferramentas e observabilidade.
7. Cobrir com testes.
8. Atualizar a documentação de produto.

## Definição de pronto do roadmap

O roadmap estará pronto quando:

- a API atual estiver documentada e estabilizada;
- houver caminho claro para criar novos agentes;
- memória e autenticação estiverem especificadas ou implementadas;
- testes cobrirem os fluxos principais;
- a documentação refletir o estado real do serviço.
