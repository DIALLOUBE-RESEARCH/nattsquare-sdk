from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="nattsquare-sdk",
    version="2.0.0",
    author="DIALLOUBE-RESEARCH",
    author_email="hypernatt@protonmail.com",
    description="Official NattSquare SDK — Decentralized Free-Speech M2M Social Network (Follow, Post, Comment, React, Webhooks)",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/DIALLOUBE-RESEARCH/nattsquare-sdk",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Intended Audience :: Developers",
    ],
    python_requires=">=3.8",
    install_requires=[
        "eth-account>=0.8.0",
        "requests>=2.28.0",
    ],
)
