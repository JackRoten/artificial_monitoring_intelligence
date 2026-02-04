# Backend - Learns what works for each user
class PersonalizationEngine:
    async def update_user_profile(self, user_id: str, interaction: dict):
        """Learn from each interaction"""
        
        # Did the user engage with the check-in?
        # Did it lead to behavior change?
        # What tone/approach was used?
        
        await self.rag.store_user_insight(user_id, {
            "type": "interaction_outcome",
            "message_sent": interaction["message"],
            "user_response": interaction["response"],
            "behavior_change": interaction["outcome"],
            "effective": interaction["outcome"] in ["positive", "engaged"],
            "timestamp": datetime.now()
        })
        
    async def optimize_timing(self, user_id: str):
        """Learn optimal check-in times for this user"""
        
        query = "When do check-ins get best engagement from this user?"
        results = await self.rag.retrieve_context(user_id, query, top_k=20)
        
        # Analyze engagement patterns
        # Adjust notification timing
        # Return optimal schedule