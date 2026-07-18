---
name: python-beautifulsoup4
version: 4.14.3
src: https://files.pythonhosted.org/packages/source/b/beautifulsoup4/beautifulsoup4-{version}.tar.gz
depends: [python, python-soupsieve, python-typing-extensions, python-chardet, python-html5lib, python-lxml]
make_depends: [python-build, python-installer, python-hatchling]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
