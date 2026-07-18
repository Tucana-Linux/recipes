---
name: screen
version: 5.0.1
src: https://gnu.mirror.constant.com/screen/screen-{version}.tar.gz
depends: [pam]
---
# Get Package

# Build

sh autogen.sh                                 &&
./configure --prefix=/usr                     \
            --infodir=/usr/share/info         \
            --mandir=/usr/share/man           \
            --with-socket-dir=/run/screen     \
            --with-pty-group=5                \
            --with-sys-screenrc=/etc/screenrc &&

sed -i -e "s%/usr/local/etc/screenrc%/etc/screenrc%" {etc,doc}/* 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
