from setuptools import setup, find_packages

setup(
    name="rag_project",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "openai>=1.0.0",
        "fastapi>=0.100.0",
        # Add other dependencies here
    ],
)
