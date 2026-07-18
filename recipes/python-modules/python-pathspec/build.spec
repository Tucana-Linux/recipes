---
name: python-pathspec
version: 1.0.4
src: https://files.pythonhosted.org/packages/source/p/pathspec/pathspec-{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build

python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
