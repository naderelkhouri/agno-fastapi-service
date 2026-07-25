import os
from typing import Optional
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.models.google import Gemini
from agno.models.groq import Groq
from agno.models.ollama import Ollama
from agno.tools.duckduckgo import DuckDuckGoTools

from app.config import settings

def get_model(provider: Optional[str] = None, model_name: Optional[str] = None):
    """
    Instancia o modelo LLM apropriado com base no provedor e nome do modelo.
    """
    provider = (provider or settings.DEFAULT_MODEL_PROVIDER).lower()
    
    if provider == "openai":
        api_key = settings.OPENAI_API_KEY or os.getenv("OPENAI_API_KEY")
        if not api_key or "sua-chave" in api_key:
            raise ValueError("OPENAI_API_KEY não foi configurada no arquivo .env ou nas variáveis de ambiente.")
        name = model_name or settings.DEFAULT_MODEL_NAME or "gpt-4o-mini"
        return OpenAIChat(id=name, api_key=api_key)
        
    elif provider in ["google", "gemini"]:
        api_key = settings.GEMINI_API_KEY or os.getenv("GEMINI_API_KEY")
        if not api_key or "sua-chave" in api_key:
            raise ValueError("GEMINI_API_KEY não foi configurada no arquivo .env ou nas variáveis de ambiente.")
        name = model_name or "gemini-2.5-flash"
        return Gemini(id=name, api_key=api_key)
        
    elif provider == "groq":
        api_key = settings.GROQ_API_KEY or os.getenv("GROQ_API_KEY")
        if not api_key or "sua-chave" in api_key:
            raise ValueError("GROQ_API_KEY não foi configurada no arquivo .env ou nas variáveis de ambiente.")
        name = model_name or "llama-3.3-70b-versatile"
        return Groq(id=name, api_key=api_key)
        
    elif provider == "ollama":
        name = model_name or "llama3"
        return Ollama(id=name)
        
    else:
        api_key = settings.OPENAI_API_KEY or os.getenv("OPENAI_API_KEY")
        if not api_key or "sua-chave" in api_key:
            raise ValueError(f"Provedor '{provider}' não reconhecido ou OPENAI_API_KEY ausente.")
        name = model_name or "gpt-4o-mini"
        return OpenAIChat(id=name, api_key=api_key)


def create_agent(
    agent_type: str = "assistant",
    provider: Optional[str] = None,
    model_name: Optional[str] = None
) -> Agent:
    """
    Cria e configura uma instância de Agente Agno com os modelos e ferramentas adequados.
    """
    model = get_model(provider=provider, model_name=model_name)
    agent_type_clean = agent_type.lower()
    
    if agent_type_clean == "web_search":
        return Agent(
            name="WebSearchAgent",
            model=model,
            instructions=[
                "Você é um agente especialista em pesquisa na web.",
                "Sempre pesquise informações atualizadas usando a ferramenta DuckDuckGo quando a pergunta exigir dados recentes.",
                "Forneça respostas claras, bem estruturadas em markdown e cite suas fontes de forma objetiva.",
                "Responda no mesmo idioma em que o usuário perguntou."
            ],
            tools=[DuckDuckGoTools()],
            show_tool_calls=True,
            markdown=True
        )
    else:
        # Agente Assistente Padrão
        return Agent(
            name="AssistantAgent",
            model=model,
            instructions=[
                "Você é um assistente virtual inteligente e prestativo.",
                "Responda às perguntas de maneira precisa, profissional e clara.",
                "Utilize formatação Markdown para organizar melhor a informação (títulos, listas, código).",
                "Responda no mesmo idioma em que o usuário perguntou."
            ],
            markdown=True
        )
