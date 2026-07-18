---
name: python-requests
version: 2.32.5
src: https://github.com/psf/requests/releases/download/v{version}/requests-{version}.tar.gz
depends: [python, python-urllib3, python-chardet, python-idna]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1
