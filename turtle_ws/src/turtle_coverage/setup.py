from glob import glob
import os

from setuptools import setup

package_name = 'turtle_coverage'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='rokey',
    maintainer_email='user@example.com',
    description='Turtlesim coverage exploration with dynamic obstacle avoidance.',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'coverage_controller = turtle_coverage.coverage_controller:main',
            'obstacle_controller = turtle_coverage.obstacle_controller:main',
        ],
    },
)
