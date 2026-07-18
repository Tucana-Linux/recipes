---
name: ca-certificates
version: 1.14
src: https://github.com/lfs-book/make-ca/archive/v{version}/make-ca-{version}.tar.gz
depends: [p11-kit]
make_depends: [make, coreutils]
---
#HOLD_TUCANA

# Get Package

# Build

# Install
sudo make DESTDIR=$PKG_DIR install
mkdir -p $PKG_DIR/usr/bin
install -vdm755 $PKG_DIR/etc/ssl/local
mkdir -p $PKG_DIR/etc/ssl/certs/
ln -svf /etc/pki/tls/certs/ca-bundle.crt $PKG_DIR/etc/ssl/certs/ca-certificates.crt

sudo 

# Install on host
cp -rpv $PKG_DIR/* /
