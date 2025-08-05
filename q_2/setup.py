from setuptools import setup, find_packages

setup(
    name='hil_planning_ai_assistant',
    version='0.1.0',
    author='Your Name',
    author_email='your.email@example.com',
    description='A collaborative AI assistant with human-in-the-loop and intelligent task planning features.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/hil_planning_ai_assistant',
    packages=find_packages(),
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
    install_requires=[
        'flask',
        'requests',
        'numpy',
        'pandas',
        'matplotlib',
        'scikit-learn',
    ],
    entry_points={
        'console_scripts': [
            'hil_assistant=hil_assistant.main:main',
        ],
    },
    include_package_data=True,
    zip_safe=False,
)