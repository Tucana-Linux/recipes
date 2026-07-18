---
name: python-pam
version: 2.0.2
src: https://pypi.org/packages/source/p/python-pam/python-pam-{version}.tar.gz
depends: [python, python-six]
---
# Get Package

# Build
ln -sf /usr/bin/python3 /usr/bin/python
export PYTHON=python3
 python -m build --wheel --no-isolation

# Install
sudo python3 -m installer --destdir="$PKG_DIR" dist/*.whl

rm /usr/bin/python
