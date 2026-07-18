---
name: x264
version: t3
make_depends: [nasm]
---
# Download package (using pkg-tar script)
bash pkg-tar/x264

# Get Package

# Build

./configure --prefix=/usr \
            --enable-shared \
            --disable-cli

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
