---
name: python-typogrify
version: 2.1.0
src: https://files.pythonhosted.org/packages/source/t/typogrify/typogrify-{version}.tar.gz
depends: [python-smartypants]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
