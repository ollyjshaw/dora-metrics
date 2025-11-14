from setuptools import setup, find_packages

setup(
    name="dora_beta",
    packages=find_packages(where='src'),
    include_package_data=True,
    package_dir={'': 'src'},
)
