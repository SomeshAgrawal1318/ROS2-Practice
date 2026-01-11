from setuptools import find_packages, setup

package_name = 'tf2_practice'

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
                    'robot_tf = tf2_practice.robot_dynamic_tf_broadcaster:main',
                    'camera_point_pub = tf2_practice.camera_point_publisher:main',
                    'point_tf_listener = tf2_practice.point_transform_listener:main',
        ],
    },
)
