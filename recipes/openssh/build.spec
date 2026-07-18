---
name: openssh
version: 10.2p1
src: https://ftp.openbsd.org/pub/OpenBSD/OpenSSH/portable/openssh-{version}.tar.gz
depends: [pam, mitkrb]
extra_src:
  - https://www.linuxfromscratch.org/blfs/downloads/systemd/blfs-systemd-units-$BLFS_SYSTEMD_VER.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr                        \
	--sysconfdir=/etc/ssh                    \
        --with-privsep-path=/var/lib/sshd        \
	--with-default-path=/usr/bin             \
        --without-zlib-version-check             \
	--with-superuser-path=/usr/sbin:/usr/bin \
	--with-pid-dir=/run    

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
# Thanks to LFS Again
tar -xvf blfs-systemd-units-$BLFS_SYSTEMD_VER.tar.xz
cd blfs-systemd-units-$BLFS_SYSTEMD_VER
make DESTDIR=$PKG_DIR install-sshd
cd ..
# Place doc and extra files in
mkdir -p $PKG_DIR/usr/bin
mkdir -p $PKG_DIR/usr/share/doc
mkdir -p $PKG_DIR/usr/share/man/man1
install -v -m755    contrib/ssh-copy-id $PKG_DIR/usr/bin     &&

install -v -m644    contrib/ssh-copy-id.1 $PKG_DIR/usr/share/man/man1 
install -v -m755 -d $PKG_DIR/usr/share/doc/openssh
install -v -m644    INSTALL LICENCE OVERVIEW README* $PKG_DIR/usr/share/doc/openssh
install  -v -m700 -d $PKG_DIR/var/lib/sshd
chown    -v root:sys $PKG_DIR/var/lib/sshd

sudo
