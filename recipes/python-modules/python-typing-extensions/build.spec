---
name: python-typing-extensions
version: 4.15.0
src: https://files.pythonhosted.org/packages/source/t/typing_extensions/typing_extensions-{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
