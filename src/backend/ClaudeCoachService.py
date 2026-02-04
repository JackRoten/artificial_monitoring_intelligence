# Backend - Claude Service
class ClaudeCoachService:
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.rag = DigitalWellnessRAG()
        
    async def generate_morning_checkin(self, user_id: str) -> str:
        # Gather today's context
        user_data = await self._get_user_data(user_id)
        
        # RAG retrieval
        query = f"""
        Morning check-in context for user:
        - Yesterday's usage: {user_data['yesterday_summary']}
        - Today's calendar: {user_data['calendar_preview']}
        - Recent patterns
        """
        
        rag_context = await self.rag.retrieve_context(user_id, query, top_k=7)
        
        # Build Claude prompt
        system_prompt = """You are a supportive digital wellness coach. Your role is to:
        - Help users build healthier relationships with technology
        - Be encouraging, never judgmental or shame-based
        - Provide specific, actionable suggestions
        - Reference their personal patterns and history
        - Keep messages brief (2-3 sentences max for notifications)
        - Adapt your tone to what works for this specific user
        
        Key principles:
        - Quality over quantity: not all screen time is bad
        - Meet them where they are: small progress over perfection
        - Curiosity over judgment: help them understand their patterns
        - Agency: they're the expert on their life, you're a guide
        """
        
        user_prompt = f"""Generate a brief morning check-in notification.
        
        User's Context:
        {rag_context}
        
        Yesterday's usage summary:
        {user_data['yesterday_summary']}
        
        Today's schedule:
        {user_data['calendar_preview']}
        
        Create a 2-3 sentence notification that:
        1. Briefly acknowledges yesterday (celebrate wins or note struggles empathetically)
        2. Sets ONE specific intention for today based on their schedule and patterns
        3. Feels personal and conversational
        
        Return ONLY the notification text, no preamble."""
        
        response = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=200,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}]
        )
        
        notification_text = response.content[0].text
        
        # Store this interaction for future RAG
        await self.rag.store_user_insight(user_id, {
            "type": "coach_message",
            "timestamp": datetime.now(),
            "message": notification_text,
            "context_used": rag_context
        })
        
        return notification_text
    
    async def generate_realtime_intervention(
        self, 
        user_id: str, 
        trigger: dict
    ) -> dict:
        """Generate contextual check-in during active use"""
        
        # Build query about this specific situation
        query = f"""
        User is currently: {trigger['behavior']}
        App: {trigger['app']}
        Time: {trigger['time']}
        Pattern: {trigger['detected_pattern']}
        What has worked before in similar situations?
        """
        
        rag_context = await self.rag.retrieve_context(user_id, query, top_k=5)
        
        system_prompt = """You're intervening in real-time to help someone who might be falling into an unhealthy usage pattern.
        
        Your intervention should:
        - Name what you're noticing without judgment
        - Ask a question that promotes self-awareness
        - Offer 2-3 specific alternatives if appropriate
        - Be brief—they're mid-scroll, not in reflection mode
        - Never be preachy or create shame
        
        Remember: sometimes they're using the app intentionally and that's fine. Help them distinguish intentional from compulsive."""
        
        user_prompt = f"""Current situation:
        {json.dumps(trigger, indent=2)}
        
        Relevant history:
        {rag_context}
        
        Generate a brief intervention message and 2-3 action options.
        
        Format as JSON:
        {{
            "message": "brief check-in question or observation",
            "options": [
                {{"label": "option 1", "action": "action_code"}},
                {{"label": "option 2", "action": "action_code"}}
            ]
        }}"""
        
        response = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=300,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}]
        )
        
        return json.loads(response.content[0].text)