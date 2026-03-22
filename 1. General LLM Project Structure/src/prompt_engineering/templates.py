from typing import Dict, Any, Optional
import yaml
import os

class PromptTemplate:
    """
    Represents a single prompt template.
    """
    def __init__(self, template: str, input_variables: Optional[list] = None):
        self.template = template
        self.input_variables = input_variables or []

    def format(self, **kwargs) -> str:
        """
        Format the template with the provided variables.
        """
        # Basic validation to ensure all required variables are provided
        # In a real app, we might check if kwargs keys match input_variables
        return self.template.format(**kwargs)

class TemplateManager:
    """
    Manages loading and retrieving prompt templates.
    """
    def __init__(self, templates_path: str):
        self.templates: Dict[str, PromptTemplate] = {}
        self._load_templates(templates_path)

    def _load_templates(self, path: str) -> None:
        """
        Load templates from a YAML file.
        """
        if not os.path.exists(path):
            # Handle missing file gracefully or raise error
            print(f"Warning: Template file {path} not found.")
            return

        with open(path, 'r') as f:
            data = yaml.safe_load(f) or {}
            
        for name, content in data.items():
            # Handle both simple string templates and complex objects
            if isinstance(content, str):
                self.templates[name] = PromptTemplate(content)
            elif isinstance(content, dict):
                self.templates[name] = PromptTemplate(
                    template=content.get('template', ''),
                    input_variables=content.get('input_variables', [])
                )

    def get_template(self, name: str) -> PromptTemplate:
        """
        Retrieve a template by name.
        """
        template = self.templates.get(name)
        if not template:
            raise ValueError(f"Template '{name}' not found in loaded templates.")
        return template

