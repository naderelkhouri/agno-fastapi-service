# Checklist de execução por sprint — API de Agentes (`agno-fastapi-service`)

**Última atualização:** 2026-07-25  
**Base:** `/home/nader/Documents/agno-fastapi-service/docs/roadmaps/api-de-agentes-roadmap.md`
**Base arquitetural:** `/home/nader/Documents/agno-fastapi-service/docs/architecture/api-de-agentes-architecture.md`

> Plano de execução em sprints curtos para transformar o roadmap em entregas práticas.

## Objetivo do plano

Levar a API de agentes da base atual para uma versão mais segura, extensível e pronta para evolução, sem misturar prioridades nem aumentar o escopo de uma vez.

## Sprint 0 — Preparação e baseline

**Duração sugerida:** 2 a 3 dias

### Checklist

- [ ] confirmar o estado atual do serviço;
- [ ] revisar `README.md` e `.env.example`;
- [ ] remover segredos versionados;
- [ ] documentar forma oficial de executar localmente;
- [ ] validar quais arquivos fazem parte da base canônica;
- [ ] registrar pendências abertas da implementação atual.

### Saída esperada

- Base segura e documentada para iniciar a evolução.

## Sprint 1 — Contrato da API

**Duração sugerida:** 3 a 5 dias

### Checklist

- [ ] revisar `ChatRequest`, `ChatResponse` e `HealthResponse`;
- [ ] definir erros padronizados para falhas de modelo e provedor;
- [ ] garantir que `chat` e `chat/stream` compartilhem as mesmas regras de entrada;
- [ ] reforçar validação de payload;
- [ ] adicionar exemplos de uso ao README;
- [ ] revisar status codes esperados.

### Saída esperada

- Contrato estável e previsível para consumidores externos.

## Sprint 2 — Catálogo de agentes

**Duração sugerida:** 3 a 5 dias

### Checklist

- [ ] listar os agentes suportados oficialmente;
- [ ] separar instruções por tipo de agente;
- [ ] centralizar a criação de agentes em um ponto único;
- [ ] documentar quando usar `assistant` e quando usar `web_search`;
- [ ] desenhar o primeiro agente adicional, se fizer sentido;
- [ ] definir regra para inclusão de novos agentes.

### Saída esperada

- Estrutura pronta para crescer sem quebrar o endpoint principal.

## Sprint 3 — Memória e sessões

**Duração sugerida:** 3 a 5 dias

### Checklist

- [ ] definir o nível de persistência: sessão, usuário ou ambos;
- [ ] definir quais metadados serão salvos;
- [ ] acrescentar contrato explícito de sessão no payload;
- [ ] documentar retenção e limpeza de histórico;
- [ ] validar como o agente mantém continuidade de conversa;
- [ ] planejar futuro storage para memória;
- [ ] prever que, quando o agente não souber prosseguir, a saída padrão é intervenção humana.

### Saída esperada

- A API consegue preservar contexto básico entre interações.

## Sprint 4 — Segurança operacional

**Duração sugerida:** 3 a 5 dias

### Checklist

- [ ] definir autenticação por API key ou token;
- [ ] restringir CORS por ambiente;
- [ ] aplicar rate limiting;
- [ ] revisar exposição de segredos;
- [ ] validar origem e payload em rotas sensíveis;
- [ ] documentar política mínima de segurança.

### Saída esperada

- API com barreiras mínimas contra abuso e uso indevido.

## Sprint 5 — Ferramentas e capacidades

**Duração sugerida:** 3 a 5 dias

### Checklist

- [ ] inventariar ferramentas permitidas;
- [ ] separar ferramentas por agente;
- [ ] documentar acesso à web;
- [ ] preparar caminho para ferramentas de banco de dados;
- [ ] definir limites para ferramentas externas;
- [ ] evitar ferramentas destrutivas sem política clara.

### Saída esperada

- Cada agente usa apenas o conjunto de ferramentas apropriado.

## Sprint 6 — Observabilidade e operação

**Duração sugerida:** 2 a 4 dias

### Checklist

- [ ] adicionar logs estruturados;
- [ ] correlacionar requisições por `session_id` ou `user_id`;
- [ ] revisar métricas de erro e latência;
- [ ] melhorar health check, se necessário;
- [ ] criar checklist de troubleshooting;
- [ ] definir o que precisa aparecer em logs de erro.

### Saída esperada

- Falhas e gargalos ficam mais fáceis de diagnosticar.

## Sprint 7 — Testes e qualidade

**Duração sugerida:** 3 a 5 dias

### Checklist

- [ ] criar testes para `GET /api/v1/health`;
- [ ] criar testes para `POST /api/v1/chat`;
- [ ] criar testes para `POST /api/v1/chat/stream`;
- [ ] cobrir falhas de provedor e agente;
- [ ] cobrir escolha de modelo/provedor;
- [ ] documentar como rodar os testes.

### Saída esperada

- Fluxos principais protegidos contra regressão.

## Sprint 8 — Documentação e encerramento da fase

**Duração sugerida:** 2 a 3 dias

### Checklist

- [ ] atualizar README com a arquitetura real;
- [ ] adicionar exemplos por agente;
- [ ] incluir exemplos de integração externa;
- [ ] revisar se o roadmap foi cumprido;
- [ ] decidir a próxima fase do produto;
- [ ] consolidar versão estável da API.

### Saída esperada

- Projeto pronto para manutenção e próxima evolução.

## Ordem recomendada de execução

1. Baseline e governança.
2. Contrato da API.
3. Catálogo de agentes.
4. Memória e sessões.
5. Segurança operacional.
6. Ferramentas e capacidades.
7. Observabilidade.
8. Testes e documentação.

## Definição de pronto do plano

Este plano estará pronto quando:

- a base atual estiver estabilizada;
- o contrato da API estiver documentado;
- a criação de novos agentes estiver organizada;
- memória e segurança estiverem definidas;
- testes cobrirem os fluxos principais;
- a documentação refletir o funcionamento real.
