# Arquitetura canônica — API de Agentes

**Última atualização:** 2026-07-25  
**Projeto:** `/home/nader/Documents/agno-fastapi-service`

> Esta nota consolida as premissas arquiteturais base do projeto e deve ser tratada como referência principal para decisões de evolução.

## Premissas fixas

1. **Agno é a camada nativa de gestão dos agentes.**
   - A interface nativa do Agno deve ser aproveitada como padrão.
   - Não criar camada paralela de administração sem necessidade real.

2. **Fallback humano é a saída padrão quando houver dúvida.**
   - Se o agente não souber como prosseguir, a resposta padrão é encaminhar para intervenção humana.
   - Isso vale para ambiguidade, risco, conflito de intenção, limitação técnica ou falta de contexto.

3. **A API deve permanecer simples e previsível.**
   - FastAPI continua como camada HTTP.
   - A fábrica de agentes centraliza a criação e seleção de agentes.
   - O contrato HTTP deve permanecer estável e fácil de consumir.

4. **Ferramentas e capacidades precisam de política explícita.**
   - Cada agente usa apenas ferramentas adequadas ao seu papel.
   - Ferramentas externas ou destrutivas exigem política clara.

5. **Segurança e confirmação são obrigatórias em casos sensíveis.**
   - Tarefas irreversíveis, arriscadas ou ambíguas exigem confirmação.
   - Segredos nunca devem aparecer em código, prompt ou logs.

## Separação de responsabilidade

- **Runtime da API**: FastAPI, rotas, validação, streaming e execução.
- **Gestão dos agentes**: interface nativa do Agno.
- **Catálogo de agentes**: definição de tipos suportados e quando usá-los.
- **Política de ferramentas**: o que cada agente pode ou não pode fazer.
- **Governança**: regras de fallback humano, segurança, confirmação e escopo.

## Regras operacionais

- Se houver incerteza real, pare e encaminhe para humano.
- Se a ação for sensível, peça confirmação antes de executar.
- Se a tarefa não estiver no escopo, explique o limite e proponha alternativa.
- Se o comportamento precisar de administração, preferir a interface nativa do Agno.

## O que este documento substitui

Este arquivo não substitui o SPEC, o roadmap ou o prompt-base. Ele serve como camada superior de decisão para manter alinhamento entre:

- SPEC do projeto;
- roadmap;
- checklist por sprint;
- prompt-base do agente;
- princípios operacionais.

## Próxima ação recomendada

Manter esta nota como referência canônica e, sempre que houver mudança de direção, atualizar primeiro este documento e depois os demais artefatos do projeto.
