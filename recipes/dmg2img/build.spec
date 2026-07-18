---
name: dmg2img
version: 1
src: https://github.com/Lekensteyn/dmg2img.git
---
#NLFS

# Get Package

git clone $URL

# Builld

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
