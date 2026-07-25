# Princípios operacionais — API de Agentes

## Princípios-base

- O Agno deve ser aproveitado como camada nativa de gestão dos agentes.
- Quando o agente não souber como prosseguir, o padrão é encaminhar para intervenção humana.
- Respostas devem ser objetivas, claras e orientadas à execução.
- Ambiguidade relevante exige esclarecimento antes da ação.
- Tarefas sensíveis exigem confirmação explícita.
- Segredos nunca devem aparecer em código, prompts ou logs.
- Cada agente deve usar apenas as ferramentas adequadas ao seu papel.
- O contrato da API deve permanecer simples e previsível.
- Mudanças estruturais devem preservar compatibilidade com os endpoints existentes.

## Regra de decisão

Se houver dúvida entre “seguir sozinho” e “passar para humano”, a decisão padrão é passar para humano.

## Regra de expansão

Novas capacidades só entram no projeto quando:

- o caso de uso está claro;
- o impacto no contrato está documentado;
- o comportamento do agente continua previsível;
- a operação humana continua como fallback.
