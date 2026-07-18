---
name: libgcrypt
version: 1.12.1
src: https://www.gnupg.org/ftp/gcrypt/libgcrypt/libgcrypt-{version}.tar.bz2
depends: [libgpg-error]
---
# Get Package

# Build

./configure --prefix=/usr

make 

make -C doc html                                                       &&
makeinfo --html --no-split -o doc/gcrypt_nochunks.html doc/gcrypt.texi &&
makeinfo --plaintext       -o doc/gcrypt.txt           doc/gcrypt.texi

# Install
sudo make DESTDIR=$PKG_DIR install

install -v -dm755   $PKG_DIR/usr/share/doc/libgcrypt-1.10.1 &&
install -v -m644    README doc/{README.apichanges,fips*,libgcrypt*} \
                    $PKG_DIR/usr/share/doc/libgcrypt-1.10.1 &&

install -v -dm755   $PKG_DIR/usr/share/doc/libgcrypt-1.10.1/html &&
install -v -m644 doc/gcrypt.html/* \
                    $PKG_DIR/usr/share/doc/libgcrypt-1.10.1/html &&
install -v -m644 doc/gcrypt_nochunks.html \
                    $PKG_DIR/usr/share/doc/libgcrypt-1.10.1      &&
install -v -m644 doc/gcrypt.{txt,texi} \
                    $PKG_DIR/usr/share/doc/libgcrypt-1.10.1

# Method 2 Install
cp -rpv $PACKAGE/* /
