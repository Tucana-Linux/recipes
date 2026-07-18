---
name: python-gssapi
version: 1.11.1
src: https://files.pythonhosted.org/packages/source/g/gssapi/gssapi-{version}.tar.gz
depends: [python-decorator, mitkrb, python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
