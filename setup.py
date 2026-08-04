from setuptools import setup, find_packages

setup(
    name="wsal-backend",
    version="1.0.0",
    packages=find_packages(where="."),
    package_dir={"": "."},
    install_requires=[],
)
