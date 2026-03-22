from setuptools import setup, find_packages

setup(
    name="agent_system",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "openai>=1.0.0",
        "langchain>=0.0.300",
        # Add other dependencies here
    ],
)
