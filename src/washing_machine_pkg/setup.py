from setuptools import find_packages, setup

package_name = 'washing_machine_pkg'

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
    maintainer='zeff',
    maintainer_email='agrawalsomesh1805@gmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'server = washing_machine_pkg.washing_action_server:main',
            'client = washing_machine_pkg.washing_action_client:main',
        ],
    },
)
