# Backend - RAG Service
class DigitalWellnessRAG:
    def __init__(self):
        self.vector_db = PineconeClient()  # or Weaviate, Qdrant
        self.embeddings = OpenAIEmbeddings()  # for semantic search
        
    async def store_user_insight(self, user_id: str, insight: dict):
        """Store user patterns, reflections, goals in vector DB"""
        
        # Create rich text representation
        text = self._format_insight(insight)
        
        # Generate embedding
        embedding = await self.embeddings.embed(text)
        
        # Store with metadata
        await self.vector_db.upsert(
            id=f"{user_id}_{insight['timestamp']}",
            vector=embedding,
            metadata={
                "user_id": user_id,
                "type": insight["type"],  # pattern/reflection/goal/session
                "timestamp": insight["timestamp"],
                "apps": insight.get("apps", []),
                "sentiment": insight.get("sentiment"),
                "raw_data": insight
            }
        )
    
    async def retrieve_context(self, user_id: str, query: str, top_k: int = 5):
        """Retrieve relevant context for Claude"""
        
        # Embed the query
        query_embedding = await self.embeddings.embed(query)
        
        # Search vector DB
        results = await self.vector_db.query(
            vector=query_embedding,
            filter={"user_id": user_id},
            top_k=top_k
        )
        
        # Format for Claude
        context = self._format_rag_context(results)
        return context
    
    def _format_insight(self, insight: dict) -> str:
        """Convert structured data to searchable text"""
        if insight["type"] == "session_reflection":
            return f"""
            Session: {insight['app']} for {insight['duration']} minutes
            Time: {insight['time_of_day']}
            User feeling: {insight['user_sentiment']}
            Context: {insight['context']}
            Quality rating: {insight['quality']}/5
            User note: {insight.get('note', '')}
            """
        elif insight["type"] == "pattern":
            return f"""
            Pattern detected: {insight['pattern_name']}
            Trigger: {insight['trigger']}
            Typical outcome: {insight['outcome']}
            User's relationship: {insight['user_assessment']}
            """
        # ... handle other types