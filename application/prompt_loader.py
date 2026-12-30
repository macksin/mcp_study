import os
from datetime import datetime
from typing import Dict, Optional
import re

class SystemPromptLoader:
    """Utility class for loading and processing custom system prompts with variable substitution"""
    
    def __init__(self, prompt_file: str = "system_prompt.txt", fallback_file: str = "system_prompt.example.txt"):
        self.prompt_file = prompt_file
        self.fallback_file = fallback_file
        self.variables: Dict[str, str] = {}
        
    def set_variable(self, key: str, value: str) -> None:
        """Set a custom variable for prompt substitution"""
        self.variables[key] = value
        
    def set_variables(self, variables: Dict[str, str]) -> None:
        """Set multiple custom variables"""
        self.variables.update(variables)
        
    def get_current_datetime(self) -> str:
        """Get formatted current date and time"""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S %Z").strip()
        
    def load_prompt(self, custom_variables: Optional[Dict[str, str]] = None) -> str:
        """
        Load system prompt with variable substitution
        
        Args:
            custom_variables: Additional variables to substitute
            
        Returns:
            Processed system prompt with variables substituted
        """
        # Try to load the main prompt file first
        prompt_content = self._load_prompt_file()
        
        # Prepare all variables for substitution
        all_variables = {
            "CURRENT_DATETIME": self.get_current_datetime(),
            "RESEARCH_FOCUS": self.variables.get("RESEARCH_FOCUS", "General AI and ML research"),
            "USER_PREFERENCE": self.variables.get("USER_PREFERENCE", "Detailed technical analysis"),
            **self.variables
        }
        
        # Add any custom variables passed to this method
        if custom_variables:
            all_variables.update(custom_variables)
            
        # Substitute variables in the prompt
        processed_prompt = self._substitute_variables(prompt_content, all_variables)
        
        return processed_prompt
        
    def _load_prompt_file(self) -> str:
        """Load prompt content from file with fallback"""
        # Try main prompt file first
        if os.path.exists(self.prompt_file):
            try:
                with open(self.prompt_file, 'r', encoding='utf-8') as f:
                    return f.read().strip()
            except Exception as e:
                print(f"⚠️  Error reading {self.prompt_file}: {e}")
                
        # Fall back to example file
        if os.path.exists(self.fallback_file):
            try:
                with open(self.fallback_file, 'r', encoding='utf-8') as f:
                    print(f"📝 Using fallback prompt from {self.fallback_file}")
                    return f.read().strip()
            except Exception as e:
                print(f"⚠️  Error reading {self.fallback_file}: {e}")
                
        # Default fallback prompt
        print("⚠️  No prompt files found, using default")
        return self._get_default_prompt()
        
    def _substitute_variables(self, prompt: str, variables: Dict[str, str]) -> str:
        """Substitute variables in the prompt using {VARIABLE_NAME} format"""
        result = prompt
        
        for key, value in variables.items():
            # Replace {KEY} with value
            pattern = f"{{{key}}}"
            result = result.replace(pattern, str(value))
            
        # Check for any remaining unsubstituted variables
        remaining_vars = re.findall(r'\{([^}]+)\}', result)
        if remaining_vars:
            print(f"⚠️  Warning: Unsubstituted variables found: {remaining_vars}")
            
        return result
        
    def _get_default_prompt(self) -> str:
        """Default system prompt if no files are available"""
        return f"""You are a helpful AI research assistant with access to specialized tools.

Current date and time: {self.get_current_datetime()}

You excel at:
- Searching and analyzing academic papers
- Managing files and research documentation
- Fetching and processing web content
- Providing structured analysis and insights

Use the available tools effectively and provide clear, helpful responses."""

    def preview_prompt(self, custom_variables: Optional[Dict[str, str]] = None) -> None:
        """Preview the processed prompt for debugging"""
        prompt = self.load_prompt(custom_variables)
        print("=" * 60)
        print("SYSTEM PROMPT PREVIEW:")
        print("=" * 60)
        print(prompt)
        print("=" * 60)
        print(f"Variables used: {list(self.variables.keys())}")
        if custom_variables:
            print(f"Custom variables: {list(custom_variables.keys())}")
        print("=" * 60)