---
name: nmap
version: 7.97
src: https://nmap.org/dist/nmap-{version}.tar.bz2
depends: [python-build, libpcap, liblinear, lua, pygobject3]
---
# Get Package

# Build

sed -ri Makefile.in \
    -e 's#-m build#& --no-isolation#'  \
    -e '/pip install/s#(ZENMAP|NDIFF)DIR\)/#&dist/*.whl#'
sed 's/, "setuptools-gettext"//' -i zenmap/pyproject.toml

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
