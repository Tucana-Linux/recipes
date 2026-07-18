---
name: dbus-python
version: 1.4.0
src: https://dbus.freedesktop.org/releases/dbus-python/dbus-python-{version}.tar.xz
depends: [python]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1

cp -rpv $PACKAGE/* /
