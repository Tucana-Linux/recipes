---
name: python-sphinx
version: 9.1.0
src: https://files.pythonhosted.org/packages/source/s/sphinx/sphinx-{version}.tar.gz
depends: [python-roman-numerals-py, python-alabaster, python-babel, python-docutils, python-imagesize, python-packaging, pygments, python-requests, python-snowballstemmer, python-sphinxcontrib-applehelp, python-sphinxcontrib-devhelp, python-sphinxcontrib-htmlhelp, python-sphinxcontrib-jsmath, python-sphinxcontrib-qthelp, python-sphinxcontrib-serializinghtml]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
