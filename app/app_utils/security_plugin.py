from google.adk.plugins.base_plugin import BasePlugin
from google.genai import types as genai_types
import os
from app.app_utils.logger import get_logger

logger = get_logger(__name__)

class ModelArmorPlugin(BasePlugin):
    """ADK Plugin to integrate Vertex AI Model Armor for security guardrails."""

    def __init__(self, template_id: str):
        """Initializes the plugin with a Model Armor template ID.
        
        Args:
            template_id: The full resource name of the Model Armor template.
                         Format: projects/{project}/locations/{location}/templates/{template}
        """
        self.template_id = template_id
        logger.info(f"Initialized ModelArmorPlugin with template: {template_id}")

    async def before_model_callback(self, *, callback_context, llm_request):
        """Applies Model Armor security config before the model is called."""
        if not self.template_id:
            return None

        logger.debug(f"Applying Model Armor template to agent: {callback_context.agent_name}")

        # Ensure generate_content_config exists
        if not llm_request.generate_content_config:
            llm_request.generate_content_config = genai_types.GenerateContentConfig()

        # Apply Model Armor template for both prompt and response
        # Note: We use dict access if the SDK types are not yet updated to the latest preview fields
        try:
            # The google-genai SDK 1.0+ supports model_armor_config in GenerateContentConfig
            # If not, we can inject it via the underlying dict if needed, 
            # but here we follow the standard SDK pattern.
            llm_request.generate_content_config.model_armor_config = genai_types.ModelArmorConfig(
                template_name=self.template_id
            )
        except Exception as e:
            logger.warning(f"Could not apply ModelArmorConfig via typed object: {e}. Falling back to dict.")
            # Fallback for dynamic assignment if type checking is too strict
            setattr(llm_request.generate_content_config, 'model_armor_config', {
                "template_name": self.template_id
            })

        return None
