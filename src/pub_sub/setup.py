from setuptools import find_packages, setup

package_name = 'pub_sub'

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
    maintainer_email='zeff@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'number_publisher = pub_sub.number_publisher:main',
            'number_printer = pub_sub.number_printer:main',
            'student_publisher = pub_sub.student_publisher:main',
            'student_subscriber = pub_sub.student_subscriber:main',



        ],
    },
)
