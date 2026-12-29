from setuptools import setup, find_packages
from typing import List
def get_requirements(file_path:str)->List[str]:
    '''
    This function will return the list of requirements
    '''
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace("\n", "") for req in requirements]

        if '-e .' in requirements:# this automatically triggers the installation of the package in editable mode by excuting setup.py, so we don't need to include it in the requirements list
            requirements.remove('-e .')

    return requirements
setup(
    name='mlproject',  
    version='0.0.1',
    author='Sudeshna',
    author_email='sudeshnabiswas2005@gmail.com',
    packages=find_packages(),
    #install_requires=[
    #   'pandas',
    #    'numpy',
    #    'flask',
     #   'scikit-learn'
    #]

    install_requires=get_requirements('requirements.txt')
)