from setuptools import setup, find_packages

setup(
    name='buddhiscript',
    version='0.1.0',
    description='বাংলা ফোকাসড প্রোগ্রামিং ভাষা (AI/ML Friendly)',
    long_description=open('README.md', encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author='আপনার_নাম',
    author_email='আপনার_ইমেইল@example.com',
    url='https://github.com/আপনার-লিঙ্ক/buddhiscript',
    license='MIT',
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        # requirements.txt তে থাকা ডিপেন্ডেন্সি গুলো দিন, যেমন:
        # 'numpy',
        # 'pandas',
        # 'lark',
    ],
    python_requires='>=3.8',
    include_package_data=True,
    classifiers=[
        "Programming Language :: Python :: 3",
        "Natural Language :: Bengali",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Education",
        "Topic :: Software Development :: Interpreters",
    ],
    entry_points={
        'console_scripts': [
            'buddhiscript=buddhiscript.interpreter:main',
        ],
    },
)
