# Keep Claude costs reasonable:

class CostOptimizer:
    async def should_use_claude(self, interaction_type: str) -> bool:
        """Not every interaction needs Claude"""
        
        # Template responses for common patterns
        if interaction_type in ["simple_timer", "basic_acknowledgment"]:
            return False  # Use pre-written templates
        
        # Claude for personalized, nuanced responses
        if interaction_type in ["morning_checkin", "complex_intervention"]:
            return True
        
    async def cache_common_patterns(self, user_id: str):
        """Cache frequently used RAG contexts"""
        # User's core patterns don't change daily
        # Cache their "profile" for 24hrs
        # Reduce embedding API calls
        
    async def batch_analysis(self, user_ids: List[str]):
        """Generate multiple morning check-ins in one batch"""
        # If you have 1000 users, batch the Claude requests
        # More efficient than 1000 individual API calls
