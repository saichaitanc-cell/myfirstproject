# myfirstproject
This is part of learning GITHUB operations 
Module: a .py file of reusable code, a toolbox
import x: load a module; use its tools as x.tool
from x import y: take only y from the module
Standard library: the modules that come free with Python
Library / package: an outside toolbox, installed with pip
pip: Python's installer for outside libraries
Virtual environment (venv): a private shelf of libraries for one project
activate: switches the venv on
strftime: turns a date into text using a pattern
python -m venv venv

This creates a folder called venv: your project's private shelf.

venv\Scripts\activate

This switches it on. You'll see (venv) at the start of the terminal line.

pip install pandas matplotlib

This installs the two libraries you'll need in Week 4. It takes a minute or two.

pip list