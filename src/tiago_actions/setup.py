from setuptools import find_packages, setup

package_name = 'tiago_actions'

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
            'motion_client_controller = tiago_actions.motion_client:main',
            'moveit_action_controller = tiago_actions.moveit_action:main',
            'moveit_cartesian_client_controller = tiago_actions.moveit_cartesian_client:main',
            'gripper_client_controller = tiago_actions.gripper_client:main',
            'moveit_pose_client_controller = tiago_actions.moveit_pose_client:main',
            'pick_simple_controller = tiago_actions.pick_simple:main',
            'place_simple_controller = tiago_actions.place_simple:main',
            'example_mcp_controller = tiago_actions.example_mcp:main'
        ],
    },
)
