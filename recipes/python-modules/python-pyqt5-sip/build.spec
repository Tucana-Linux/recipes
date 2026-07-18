---
name: python-pyqt5-sip
version: 12.16.0
src: https://files.pythonhosted.org/packages/source/P/PyQt5-sip/PyQt5_sip-{version}.tar.gz
depends: [python-sip, qt5, python, python-packaging, setuptools, tomli-w]
make_depends: [python-build, python-installer, python-packaging, setuptools, tomli-w]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
