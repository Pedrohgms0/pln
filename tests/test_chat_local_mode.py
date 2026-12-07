from unittest.mock import Mock

from src import chat_rag_service
from src.chat_rag_service import RAGChatService


def test_chat_uses_local_rag_without_calling_n8n(monkeypatch):
    collection_name = "cancer_esofago_group_11_epidemiologia"
    result_chunk = {
        "chunk_id": "cancer_esofago_corpus_v1_chunk_123",
        "content": "Trecho de epidemiologia.",
        "source_collection": collection_name,
    }
    multi_agent = Mock()
    multi_agent.get_knowledge_sources_info.return_value = [{"name": collection_name}]
    multi_agent.query_knowledge_sources.return_value = [result_chunk]

    monkeypatch.setattr(chat_rag_service.config, "USE_N8N", False)
    monkeypatch.setattr(chat_rag_service, "QdrantVectorStore", Mock)
    monkeypatch.setattr(chat_rag_service, "MultiAgentChatService", lambda: multi_agent)

    service = RAGChatService()
    service.generate_response = Mock(
        return_value="Resposta local [cancer_esofago_corpus_v1_chunk_123]"
    )
    service.send_to_n8n = Mock(side_effect=AssertionError("n8n não deve ser chamado"))
    session_id = service.create_session()

    result = service.chat(
        session_id=session_id,
        message="Quais são as tendências epidemiológicas?",
        collection_names=[collection_name],
    )

    assert result["processed_by"] == "local"
    assert result["sources"] == [result_chunk]
    assert result["response"].endswith("[cancer_esofago_corpus_v1_chunk_123]")
    service.send_to_n8n.assert_not_called()
