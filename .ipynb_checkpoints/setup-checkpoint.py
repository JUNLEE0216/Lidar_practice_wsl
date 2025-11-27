from setuptools import setup

package_name = 'datapack'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools','roslibpy'],
    zip_safe=True,
    maintainer='yourname',
    maintainer_email='your@email.com',
    description='Mock Lidar data publisher',
    license='Apache License 2.0',
    entry_points={
        'console_scripts': [
            'lidar_pub_node = datapack.lidar_pub_node:main',
            'turtle_controller = datapack.turtle_controller:main',
        ],
    },
)