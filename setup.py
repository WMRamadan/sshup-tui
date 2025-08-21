from setuptools import setup, find_packages

setup(
    name="sshup",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pyyaml>=6.0",
    ],
    entry_points={
        "console_scripts": [
            "sshup=sshup.main:main",
        ],
    },
    include_package_data=True,
    description="A simple SSH Manager",
    author="Wael Ramadan",
    python_requires=">=3.7",
)
