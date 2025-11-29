"""Setup script for Semantic Interlinker."""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
readme_file = Path(__file__).parent / "README.md"
long_description = ""
if readme_file.exists():
    long_description = readme_file.read_text(encoding="utf-8")

setup(
    name="semantic-interlinker",
    version="1.0.0",
    author="Pushkar Singh",
    description="A tool for discovering internal linking opportunities using semantic analysis",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/semantic-interlinker",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.8",
    install_requires=[
        "beautifulsoup4>=4.11.1",
        "certifi>=2022.12.7",
        "chardet>=5.0.0",
        "lxml>=4.9.2",
        "pandas>=1.5.3",
        "numpy>=1.24.1",
        "scikit-learn>=1.2.0",
        "scipy>=1.10.0",
        "sentence-transformers>=2.2.2",
        "torch>=1.13.1",
        "transformers>=4.25.1",
        "Scrapy>=2.7.1",
        "scrapydo>=0.2.2",
        "PyYAML>=6.0",
        "xlsxwriter>=3.0.0",
        "openpyxl>=3.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "semantic-interlinker=semantic_interlinker.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Internet :: WWW/HTTP :: Indexing/Search",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    keywords="seo, semantic-analysis, internal-linking, nlp, bert",
)
