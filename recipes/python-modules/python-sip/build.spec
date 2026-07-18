---
name: python-sip
version: 6.15.3
src: https://files.pythonhosted.org/packages/source/s/sip/sip-{version}.tar.gz
depends: [python, python-packaging, setuptools, tomli-w]
make_depends: [python-build, python-installer, python-packaging, setuptools, tomli-w]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
