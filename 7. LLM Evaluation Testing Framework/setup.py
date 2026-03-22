from setuptools import setup, find_packages

setup(
    name="llm_evaluation_framework",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "transformers>=4.30.0",
        "evaluate>=0.4.0",
        "pandas>=2.0.0",
    ],
)
