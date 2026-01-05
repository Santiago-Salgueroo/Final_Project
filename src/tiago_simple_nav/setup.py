from setuptools import find_packages, setup

package_name = 'tiago_simple_nav'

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
    maintainer='ssalguero',
    maintainer_email='ssalguero@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'simple_goal_controller = tiago_simple_nav.simple_goal:main',
            'waypoint_controller = tiago_simple_nav.waypoint_controller:main',
        ],
    },
)
