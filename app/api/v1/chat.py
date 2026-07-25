import json
from fastapi import APIRouter, HTTPException, status
from fastapi.responses import StreamingResponse
from app.models.schemas import ChatRequest, ChatResponse
from app.agents.factory import create_agent
from app.config import settings

router = APIRouter()

@router.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def chat_endpoint(payload: ChatRequest):
    """
    Endpoint para interação síncrona com os Agentes de IA da Agno.
    """
    try:
        agent = create_agent(
            agent_type=payload.agent_type,
            provider=payload.provider,
            model_name=payload.model_name
        )
        
        # Executa a chamada do agente
        run_response = agent.run(
            payload.message,
            user_id=payload.user_id,
            session_id=payload.session_id
        )
        
        # Extrai o conteúdo da resposta
        content = run_response.content if hasattr(run_response, "content") else str(run_response)
        
        provider_name = payload.provider or settings.DEFAULT_MODEL_PROVIDER
        model_used = payload.model_name or settings.DEFAULT_MODEL_NAME
        
        return ChatResponse(
            response=str(content),
            agent_type=payload.agent_type,
            provider=provider_name,
            model_name=model_used,
            session_id=payload.session_id or getattr(run_response, "session_id", None)
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro no processamento do agente: {str(e)}"
        )


@router.post("/chat/stream", tags=["Chat"])
async def chat_stream_endpoint(payload: ChatRequest):
    """
    Endpoint de streaming SSE (Server-Sent Events) para respostas em tempo real do Agente.
    """
    try:
        agent = create_agent(
            agent_type=payload.agent_type,
            provider=payload.provider,
            model_name=payload.model_name
        )
        
        def event_generator():
            try:
                response_stream = agent.run(
                    payload.message,
                    stream=True,
                    user_id=payload.user_id,
                    session_id=payload.session_id
                )
                for chunk in response_stream:
                    if hasattr(chunk, "content") and chunk.content is not None:
                        content_piece = str(chunk.content)
                    else:
                        content_piece = str(chunk)
                    
                    if content_piece:
                        payload_data = json.dumps({"content": content_piece}, ensure_ascii=False)
                        yield f"data: {payload_data}\n\n"
                        
                yield "data: [DONE]\n\n"
            except Exception as err:
                error_data = json.dumps({"error": str(err)}, ensure_ascii=False)
                yield f"data: {error_data}\n\n"

        return StreamingResponse(
            event_generator(),
            media_type="text/event-stream"
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao inicializar o streaming do agente: {str(e)}"
        )
