---
name: python-markdown
version: 3.6
src: https://files.pythonhosted.org/packages/source/M/Markdown/Markdown-{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer, pyproject-hooks]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
