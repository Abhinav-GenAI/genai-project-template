from setuptools import setup, find_packages

setup(
    name="vector_db_service",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "fastapi>=0.100.0",
        "numpy>=1.24.0",
        "faiss-cpu>=1.7.4",
    ],
)
