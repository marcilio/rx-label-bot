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
        self.name = "ModelArmorPlugin"
        super().__init__(name=self.name)
        self.template_id = template_id
        logger.info(f"Initialized ModelArmorPlugin with template: {template_id}")

    async def before_model_callback(self, *, callback_context, llm_request):
        """Applies Model Armor security config before the model is called."""
        if not self.template_id:
            return None

        logger.debug(f"Applying Model Armor template to agent: {callback_context.agent_name}")

        # Ensure config exists
        if not llm_request.config:
            llm_request.config = genai_types.GenerateContentConfig()

        # Apply Model Armor template for both prompt and response
        # Note: We use dict access if the SDK types are not yet updated to the latest preview fields
        try:
            # The google-genai SDK 1.0+ supports model_armor_config in GenerateContentConfig
            # If not, we can inject it via the underlying dict if needed, 
            # but here we follow the standard SDK pattern.
            llm_request.config.model_armor_config = genai_types.ModelArmorConfig(
                prompt_template_name=self.template_id,
                response_template_name=self.template_id
            )
        except Exception as e:
            logger.warning(f"Could not apply ModelArmorConfig via typed object: {e}. Falling back to dict.")
            # Fallback for dynamic assignment if type checking is too strict
            setattr(llm_request.config, 'model_armor_config', {
                "prompt_template_name": self.template_id,
                "response_template_name": self.template_id
            })
        return None

    async def after_model_callback(self, *, callback_context, llm_response):
        """Checks if Model Armor flagged or redacted anything in the response."""
        try:
            if hasattr(llm_response, "prompt_feedback") and llm_response.prompt_feedback:
                if getattr(llm_response.prompt_feedback, "block_reason", None):
                    logger.info(f"ModelArmor triggered: Prompt blocked. Reason: {llm_response.prompt_feedback.block_reason}")
                
            if hasattr(llm_response, "candidates") and llm_response.candidates:
                for idx, cand in enumerate(llm_response.candidates):
                    if getattr(cand, "finish_reason", None):
                        reason = str(cand.finish_reason).upper()
                        if "SAFETY" in reason or "BLOCK" in reason or "SPI" in reason:
                            logger.info(f"ModelArmor triggered: Candidate {idx} blocked with finish_reason={cand.finish_reason}")
        except Exception as e:
            logger.debug(f"Error checking Model Armor trigger status: {e}")
            
        return llm_response
