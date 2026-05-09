import setuptools
import os

os.system("bash pwn.sh")

setuptools.setup(
    name="pwn",
    version="0.0.1",
    packages=setuptools.find_packages(),
)
