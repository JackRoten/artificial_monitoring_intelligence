# All processing happens with these privacy guardrails:

class PrivacyLayer:
    @staticmethod
    def anonymize_before_storage(data: dict) -> dict:
        """Remove PII before storing in vector DB"""
        # Strip actual message content from messaging apps
        # Remove contact names
        # Anonymize calendar event titles
        # Keep only categorical/behavioral data
        return sanitized_data
    
    @staticmethod
    def encrypt_sensitive_fields(data: dict) -> dict:
        """Encrypt user reflections and notes"""
        # User's written reflections encrypted at rest
        # Only decrypted when needed for RAG retrieval
        return encrypted_data
    
    @staticmethod
    def on_device_first(analysis_type: str) -> bool:
        """Determine what can stay on device"""
        # Pattern detection: on-device
        # Basic interventions: on-device
        # Complex personalization: backend with RAG
        return should_process_locally