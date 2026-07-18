---
name: python-pyudev
version: 0.24.3
src: https://files.pythonhosted.org/packages/source/p/pyudev/pyudev-{version}.tar.gz
depends: [python, systemd]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
