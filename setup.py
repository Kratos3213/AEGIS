#!/usr/bin/env python3
"""
Setup script for AEGIS - Autonomous Ethical Goal-driven Intelligent Simulator
"""

from setuptools import setup, find_packages
import os

# Read the contents of README file
this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

# Read requirements
def read_requirements():
    with open('requirements.txt', 'r') as f:
        return [line.strip() for line in f if line.strip() and not line.startswith('#')]

setup(
    name="aegis-pentest",
    version="1.0.0",
    author="AEGIS Development Team",
    author_email="security@aegis-framework.com",
    description="Autonomous Ethical Goal-driven Intelligent Simulator - Advanced Penetration Testing Framework",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/aegis-framework/aegis",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Information Technology",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Security",
        "Topic :: System :: Networking",
        "Topic :: Software Development :: Testing",
    ],
    keywords="penetration-testing security autonomous ai ethical-hacking",
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
        ],
        "gui": [
            "streamlit>=1.25.0",
            "plotly>=5.15.0",
        ],
        "analytics": [
            "matplotlib>=3.7.0",
            "seaborn>=0.12.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "aegis=aegis_cli:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    project_urls={
        "Bug Reports": "https://github.com/aegis-framework/aegis/issues",
        "Source": "https://github.com/aegis-framework/aegis",
        "Documentation": "https://aegis-framework.readthedocs.io/",
    },
)