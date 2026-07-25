from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List

class ChatRequest(BaseModel):
    message: str = Field(..., description="A mensagem/pergunta do usuário para o agente", example="Explique como funciona o FastAPI com Agno em 3 pontos.")
    agent_type: str = Field(default="assistant", description="Tipo de agente: 'assistant' ou 'web_search'", example="assistant")
    provider: Optional[str] = Field(default=None, description="Provedor do modelo (ex: openai, google, groq, ollama). Se omitido, usa a configuração padrão.")
    model_name: Optional[str] = Field(default=None, description="Nome do modelo (ex: gpt-4o-mini, gemini-2.5-flash, llama-3.3-70b).")
    stream: bool = Field(default=False, description="Defina como True para receber respostas em streaming (SSE)")
    user_id: Optional[str] = Field(default=None, description="ID do usuário para manter contexto ou histórico")
    session_id: Optional[str] = Field(default=None, description="ID de sessão do agente")

class ChatResponse(BaseModel):
    response: str = Field(..., description="Resposta final gerada pelo agente")
    agent_type: str = Field(..., description="Nome/Tipo de agente que processou a solicitação")
    provider: str = Field(..., description="Provedor de LLM utilizado")
    model_name: str = Field(..., description="Modelo de LLM utilizado")
    session_id: Optional[str] = Field(default=None)
    metadata: Optional[Dict[str, Any]] = Field(default=None)

class HealthResponse(BaseModel):
    status: str = "healthy"
    service: str = "Agno FastAPI AI Agents API"
    version: str = "1.0.0"
    timestamp: str
