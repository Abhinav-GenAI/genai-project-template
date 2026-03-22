from setuptools import setup, find_packages

setup(
    name="llm_finetuning",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "torch>=2.0.0",
        "transformers>=4.30.0",
        "peft>=0.4.0",
        # Add other dependencies here
    ],
)
