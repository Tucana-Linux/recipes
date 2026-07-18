---
name: setuptools-scm
version: 10.0.5
src: https://files.pythonhosted.org/packages/source/s/setuptools_scm/setuptools_scm-{version}.tar.gz
depends: [setuptools, python-packaging, python-typing-extensions]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
