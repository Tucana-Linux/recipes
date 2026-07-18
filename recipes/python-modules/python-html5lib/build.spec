---
name: python-html5lib
version: 1.1
src: https://files.pythonhosted.org/packages/source/h/html5lib/html5lib-{version}.tar.gz
depends: [python-webencodings, python, python-lxml, python-genshi]
make_depends: [python-genshi, python-build, python-six, python-installer]
patches:
  - 589.patch
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
