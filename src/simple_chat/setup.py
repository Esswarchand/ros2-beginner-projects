from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'simple_chat'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='eswar',
    maintainer_email='eswar@todo.todo',
    description='Simple ROS 2 chat example',
    license='Apache License 2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'talker = simple_chat.talker:main',
            'listener = simple_chat.listener:main'
        ],
    },
)
