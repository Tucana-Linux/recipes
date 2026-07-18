---
name: python-soupsieve
version: 2.8.3
src: https://files.pythonhosted.org/packages/source/s/soupsieve/soupsieve-{version}.tar.gz
depends: [python, python-beautifulsoup4]
make_depends: [python-build, python-installer, python-hatchling]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
