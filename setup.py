from setuptools import find_packages, setup

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="directory_sso_api_client",
    version="8.0.6",
    url="https://github.com/uktrade/directory-sso-api-client",
    license="MIT",
    author="Department for Business, Innovation, Science and Trade",
    description="Python API client for Export Directory.",
    packages=find_packages(exclude=["tests.*", "tests"]),
    long_description=long_description,
    long_description_content_type="text/markdown",
    include_package_data=True,
    install_requires=[
        "directory_client_core>=7.3.1,<=8.0.0",
        "tenacity==9.1.2",
    ],
    extras_require={
        "test": [
            "django>=4.2.10,<6.0",
            "black==26.10.1",
            "flake8",
            "isort==5.6.4",
            "pytest-cov",
            "pytest-django>=3.8.0,<4.11.1",
            "pytest-sugar>=1.1.1,<2.0.0",
            "pytest==9.0.3",
            "pytest-codecov",
            "GitPython",
            "requests>=2.22.0,<3.0.0",
            "requests_mock==1.7.0",
            "setuptools",
            "twine",
            "wheel>=0.34.2,<1.0.0",
            "ruff==0.16.1",
            "pre-commit-hooks==6.0.0",
        ]
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Web Environment",
        "Framework :: Django",
        "Framework :: Django :: 2.2",
        "Framework :: Django :: 3.2",
        "Framework :: Django :: 4.2",
        "Framework :: Django :: 5.2",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Natural Language :: English",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.13",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
)
