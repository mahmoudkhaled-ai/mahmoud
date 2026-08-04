from setuptools import setup, find_packages

setup(
    name="wsal-ai-engine",
    version="1.0.0",
    description="Standalone AI inference engine for WSAL blind assistant",
    packages=find_packages(where="."),
    package_dir={"": "."},
    python_requires=">=3.11",
    install_requires=[
        "openai",
        "Pillow>=10.2.0",
        "numpy>=1.26.0",
        "loguru>=0.7.2",
    ],
)
