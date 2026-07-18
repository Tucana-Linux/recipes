---
name: gi-docgen
version: 2023.3
src: https://files.pythonhosted.org/packages/source/g/gi-docgen/gi-docgen-{version}.tar.gz
depends: [python-packaging, tomli-w, markupsafe, python-markdown, python, pygments, python-typogrify, jinja]
make_depends: [python-build, python-installer, python-markdown, pyproject-hooks]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1
