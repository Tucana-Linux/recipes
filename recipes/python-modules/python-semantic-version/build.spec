---
name: python-semantic-version
version: 2.10.0
src: https://files.pythonhosted.org/packages/source/s/semantic_version/semantic_version-{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
