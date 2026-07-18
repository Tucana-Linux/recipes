---
name: python-hatch-vcs
version: 0.5.0
src: https://files.pythonhosted.org/packages/source/h/hatch-vcs/hatch_vcs-{version}.tar.gz
depends: [python-hatchling, setuptools-scm]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
