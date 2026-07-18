---
name: ansible
version: 13.5.0
src: https://files.pythonhosted.org/packages/source/a/ansible/ansible-{version}.tar.gz
depends: [python, ansible-core]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
