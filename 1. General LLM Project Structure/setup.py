from setuptools import setup, find_packages

setup(
    name="generative_ai_project",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "openai>=1.0.0",
        "anthropic>=0.18.0",
        "pyyaml>=6.0",
        "tiktoken>=0.6.0",
        "python-dotenv>=1.0.0",
    ],
    author="Your Name",
    description="A modular Generative AI project structure",
)
