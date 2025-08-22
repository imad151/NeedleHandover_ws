from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'psm_isaac'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        #('share/' + package_name + '/rviz2', glob('rviz2/*')),
        ('share/' + package_name + '/scripts', glob('scripts/*')),
        # If you have any other resources, add here
    ],
    install_requires=[
        'setuptools',
        'numpy',
        'scipy'
    ],
    zip_safe=True,
    maintainer='imad',
    maintainer_email='imadomar2005@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'position_pub = psm_isaac.position_pub:main',
        ],
    },
)
