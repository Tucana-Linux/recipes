---
name: ansible-core
version: 2.20.4
src: https://files.pythonhosted.org/packages/source/a/ansible_core/ansible_core-{version}.tar.gz
depends: [python, python-cryptography, jinja, python-packaging, python-paramiko, pyyaml, python-resolvelib, python-typing-extensions, python-argcomplete, python-dnspython, python-jmespath, python-netaddr, python-passlib]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
