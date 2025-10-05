"""
This part of the project to package the model such that we can deploy it to any system for use.
This means we have to create a distribution file that can be installed into a system for final use

We need a setup.py file that enables us to convert our application into a distribution file

"""

import os
from setuptools import find_packages, setup
from pathlib import Path


# Metadata of our package

NAME = 'MLOps_regression_model'
DESCRIPTION = 'Train and deploy regression model following MLOps best practices'
URL = 'https://github.com/dikibe-23'
EMAIL = 'leonmanuel315@gmail.com'
AUTHOR = 'Leon Manuel'

pwd= os.path.abspath(os.path.dirname(__file__)) # present working directory
# print(pwd)

# fetch all necessary packages to be installed

def list_reqs(fname='requirements.txt'):
    with open(os.path.join(pwd, fname)) as fd:
        return [line.strip() for line in fd if not line.startswith('#')]
    
# Read the README file

try:
    with open(os.path.join(pwd, 'README.md'), encoding='utf-8') as f:
        long_description = '\n' + f.read()
except FileNotFoundError:
    long_description = DESCRIPTION

# Load the package's version

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
#print(ROOT_DIR)
PACKAGE_DIR = os.path.join(ROOT_DIR, NAME)
#print(PACKAGE_DIR)

# PACKAGE_DIR = os.path.join(ROOT_DIR, NAME)

# print(PACKAGE_DIR)

about = {}
with open(os.path.join(PACKAGE_DIR, 'VERSION')) as f:
    _version = f.read().strip()
    about['__version__'] = _version



# call the set up function

setup(
    name=NAME,
    version=about['__version__'],
    description=DESCRIPTION,
    long_description=long_description,
    long_description_content_type='text/markdown',
    author=AUTHOR,
    author_email=EMAIL,
    url=URL,
    packages=find_packages(exclude=('tests',)),
    package_data={'MLOps_regression_model': ['VERSION']},
    install_requires=list_reqs(),
    extras_require={},
    include_package_data=True,
    license='MIT',
    classifiers=[
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: Implementation :: CPython',
        'Programming Language :: Python :: Implementation :: PyPy'
    ]
)


    
