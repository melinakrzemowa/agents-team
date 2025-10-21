"""
Configuration management for AI Software House
"""

import os
from typing import Optional
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

load_dotenv()


class Config:
    """Configuration class for managing environment variables and model settings"""
    
    # AI Model Configuration
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    MODEL_PROVIDER = os.getenv("MODEL_PROVIDER", "openai")
    
    # Agent Models
    MID_DEVELOPER_MODEL = os.getenv("MID_DEVELOPER_MODEL", "gpt-4o-mini")
    SENIOR_DEVELOPER_MODEL = os.getenv("SENIOR_DEVELOPER_MODEL", "gpt-4o")
    PM_MODEL = os.getenv("PM_MODEL", "gpt-4o")
    TESTER_MODEL = os.getenv("TESTER_MODEL", "gpt-4o-mini")
    
    # Model Temperatures
    MID_DEVELOPER_TEMPERATURE = float(os.getenv("MID_DEVELOPER_TEMPERATURE", "0.7"))
    SENIOR_DEVELOPER_TEMPERATURE = float(os.getenv("SENIOR_DEVELOPER_TEMPERATURE", "0.5"))
    PM_TEMPERATURE = float(os.getenv("PM_TEMPERATURE", "0.6"))
    TESTER_TEMPERATURE = float(os.getenv("TESTER_TEMPERATURE", "0.7"))
    
    # GitHub Configuration
    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
    GITHUB_OWNER = os.getenv("GITHUB_OWNER")
    GITHUB_REPO = os.getenv("GITHUB_REPO")
    GITHUB_PROJECT_ID = os.getenv("GITHUB_PROJECT_ID")
    
    # Browser Testing
    BROWSER_TYPE = os.getenv("BROWSER_TYPE", "chromium")
    BROWSER_HEADLESS = os.getenv("BROWSER_HEADLESS", "true").lower() == "true"
    
    # Code Execution
    USE_DOCKER = os.getenv("USE_DOCKER", "false").lower() == "true"
    
    # System Configuration
    WORK_DIR = os.getenv("WORK_DIR", "./workspace")
    MAX_ITERATIONS = int(os.getenv("MAX_ITERATIONS", "10"))
    VERBOSE = os.getenv("VERBOSE", "true").lower() == "true"
    AUTO_CONTINUE = os.getenv("AUTO_CONTINUE", "false").lower() == "true"
    
    @staticmethod
    def get_llm(model_name: Optional[str] = None, temperature: float = 0.7):
        """
        Get the appropriate LLM based on model name and provider.
        
        Args:
            model_name: Name of the model (e.g., gpt-4, claude-3-sonnet)
            temperature: Temperature for model responses
        
        Returns:
            LLM instance
        """
        if model_name is None:
            model_name = Config.PM_MODEL
        
        # Determine provider based on model name
        if model_name.startswith("claude"):
            if not Config.ANTHROPIC_API_KEY:
                raise ValueError("ANTHROPIC_API_KEY not set in environment")
            
            return ChatAnthropic(
                model=model_name,
                anthropic_api_key=Config.ANTHROPIC_API_KEY,
                temperature=temperature
            )
        else:
            # Default to OpenAI
            if not Config.OPENAI_API_KEY:
                raise ValueError("OPENAI_API_KEY not set in environment")
            
            return ChatOpenAI(
                model=model_name,
                openai_api_key=Config.OPENAI_API_KEY,
                temperature=temperature
            )
    
    @staticmethod
    def validate_config():
        """Validate that required configuration is present"""
        errors = []
        
        # Check AI API keys
        if not Config.OPENAI_API_KEY and not Config.ANTHROPIC_API_KEY:
            errors.append("Either OPENAI_API_KEY or ANTHROPIC_API_KEY must be set")
        
        # Check GitHub configuration
        if not Config.GITHUB_TOKEN:
            errors.append("GITHUB_TOKEN is required")
        
        if not Config.GITHUB_OWNER:
            errors.append("GITHUB_OWNER is required")
        
        if errors:
            raise ValueError(
                "Configuration validation failed:\n" + "\n".join(f"- {e}" for e in errors)
            )
        
        return True


# Validate configuration on import
try:
    Config.validate_config()
except ValueError as e:
    print(f"⚠ Warning: {e}")
    print("Please check your .env file and ensure all required variables are set.")

