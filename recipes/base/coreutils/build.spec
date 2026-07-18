---
name: coreutils
version: 9.10
src: https://gnu.mirror.constant.com/coreutils/coreutils-{version}.tar.xz
depends: [gettext, glibc, gmp, grep, libcap, openssl, attr, acl]
---
# Get Package

# Build
autoreconf -fv
automake -af
export FORCE_UNSAFE_CONFIGURE=1
./configure --prefix=/usr                     \
	--enable-install-program=hostname \
        --enable-no-install-program=kill,uptime

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

mkdir -p /pkgs/coreutils/usr/sbin
mv -v /usr/bin/chroot /usr/sbin
mv -v /pkgs/coreutils/usr/bin/chroot /pkgs/coreutils/usr/sbin
