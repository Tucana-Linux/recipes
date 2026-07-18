---
name: jinja
version: 3.1.6
src: https://files.pythonhosted.org/packages/source/j/jinja2/jinja2-{version}.tar.gz
depends: [python, markupsafe]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
