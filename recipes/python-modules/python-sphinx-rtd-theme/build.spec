---
name: python-sphinx-rtd-theme
version: 3.1.0
src: https://files.pythonhosted.org/packages/source/s/sphinx_rtd_theme/sphinx_rtd_theme-{version}.tar.gz
depends: [python-sphinx, python-sphinxcontrib-jquery]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
