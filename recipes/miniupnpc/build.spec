---
name: miniupnpc
version: 2.3.3
src: http://miniupnp.free.fr/files/miniupnpc-{version}.tar.gz
depends: [glibc, python]
make_depends: [setuptools]
---
# Get Package

# Build
make 
python setup.py build

# Install
# Fix header file missing stddef.h
sudo make DESTDIR=$PKG_DIR install
sed -i '/miniupnpctypes.h/ a #include <stddef.h>' $PKG_DIR/usr/include/miniupnpc/upnpcommands.h
install -Dm 644 man3/miniupnpc.3 -t $PKG_DIR/usr/share/man/man3
python setup.py install --optimize=1 --skip-build --root=$PKG_DIR
