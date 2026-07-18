---
name: newt
version: 0.52.25
src: https://releases.pagure.org/newt/newt-{version}.tar.gz
depends: [slang, popt, gpm]
---
# Get Package

# Build

sed -e '/install -m 644 $(LIBNEWT)/ s/^/#/' \
    -e '/$(LIBNEWT):/,/rv/ s/^/#/'          \
    -e 's/$(LIBNEWT)/$(LIBNEWTSH)/g'        \
    -i Makefile.in                          &&

./configure --prefix=/usr           \
            --with-gpm-support      \
            --with-python=python3.14

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
