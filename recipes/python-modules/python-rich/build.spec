---
name: python-rich
version: 14.3.4
src: https://files.pythonhosted.org/packages/source/r/rich/rich-{version}.tar.gz
depends: [pygments, python-markdown-it-py]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
