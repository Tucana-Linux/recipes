---
name: tk
version: 8.6.14
src: https://cytranet.dl.sourceforge.net/project/tcl/Tcl/{version}/tk{version}-src.tar.gz
depends: [tcl]
---
# Get Package

# Build
cd unix

./configure \
		--prefix=/usr \
		--mandir=/usr/share/man \
		--enable-threads \
		--disable-rpath \
		--enable-64bit

make 

sed -e "s@^\(TK_SRC_DIR='\).*@\1/usr/include'@" \
    -e "/TK_B/s@='\(-L\)\?.*unix@='\1/usr/lib@" \
    -i tkConfig.sh
# Install
sudo make INSTALL_ROOT=$PKG_DIR install
sudo make INSTALL_ROOT=$PKG_DIR install-private-headers
chmod -v 755 $PKG_DIR/usr/lib/libtk$MAJOR.so
mkdir -p $PKG_DIR/usr/bin/
ln -v -sf wish$MAJOR $PKG_DIR/usr/bin/wish
