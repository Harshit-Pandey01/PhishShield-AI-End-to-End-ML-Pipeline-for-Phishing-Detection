from setuptools import setup, find_packages
from typing import List


def get_requirement()->List[str]:
    '''
     this function is responsible for the installing all the libraries from the req.txt file
    '''
    requirement_lst:List[str] = []
    try:
        with open('requirements.txt','r') as file:
            # read lines from the file
            lines = file.readlines()
            # Process each line
            for line in lines:
                requirement = line.strip()
                #ignore empty line and '-e.'
                if requirement and requirement != '-e.':
                    requirement_lst.append(requirement)
    except FileNotFoundError:
        print('requirements.txt file not found!')

    return requirement_lst        

setup(
    name="PhishShield",
    version="0.0.1",
    author="Harshit",
    packages=find_packages(),
    install_requires=get_requirement()
)