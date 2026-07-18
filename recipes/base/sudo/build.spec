---
name: sudo
version: 1.9.17
src: https://www.sudo.ws/dist/sudo-{version}.tar.gz
depends: [pam, glibc]
---
# Get Package

# Build

./configure --prefix=/usr              \
            --libexecdir=/usr/lib      \
            --with-secure-path         \
            --with-all-insults         \
            --with-env-editor          \
            --with-passprompt="[sudo] password for %p: "

make 

# Install
sudo make DESTDIR=$PKG_DIR install
ln -sfv libsudo_util.so.0.0.0 $PKG_DIR/usr/lib/sudo/libsudo_util.so.0

mkdir -p $PKG_DIR/etc/pam.d

cp ../sudo $PKG_DIR/etc/pam.d/sudo
chmod 644 /etc/pam.d/sudo

cp ../00-sudo $PKG_DIR/etc/sudoers.d/00-sudo

echo "pam glibc " > $PKG_DIR/depends
echo "" > $PKG_DIR/make-depends
tar -cvapf $PACKAGE.tar.xz $PACKAGE
cp $PACKAGE.tar.xz /finished
