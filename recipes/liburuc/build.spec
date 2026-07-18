---
name: liburuc
version: 0.15.6
src: https://lttng.org/files/urcu/userspace-rcu-{version}.tar.bz2
depends: [glibc]
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
