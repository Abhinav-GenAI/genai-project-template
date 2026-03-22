from jinja2 import Template

class TemplateEngine:
    """Render prompt templates with variables."""
    def render(self, template_str: str, **variables):
        template = Template(template_str)
        return template.render(**variables)
