---
name: python-paramiko
version: 4.0.0
src: https://files.pythonhosted.org/packages/source/p/paramiko/paramiko-{version}.tar.gz
depends: [python, python-bcrypt, python-cryptography, python-invoke, python-pynacl, python-gssapi, python-pyasn1]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
