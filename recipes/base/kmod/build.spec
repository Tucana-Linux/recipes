---
name: kmod
version: 34.2
src: https://www.kernel.org/pub/linux/utils/kernel/kmod/kmod-{version}.tar.xz
depends: [glibc, xz, zlib]
make_depends: [bash, binutils, bison, coreutils, flex, gcc, gettext, glibc, gzip, make, openssl, pkgconf, sed, xz, zlib]
---
# Get Package

# Build
autoreconf -fi

./configure --prefix=/usr          \
            --sysconfdir=/etc      \
            --with-openssl         \
	    --disable-manpages \
            --with-xz              \
            --with-zstd            \
            --with-zlib

make 

# Install m2
sudo make DESTDIR=$PKG_DIR install

mkdir -p $PKG_DIR/usr/sbin
for target in depmod insmod modinfo modprobe rmmod; do
  ln -sfv ../bin/kmod /pkgs/kmod/usr/sbin/$target
done

ln -sfv kmod /pkgs/kmod/usr/bin/lsmod

# Install using method 2
cp -rpv /pkgs/kmod/* /
