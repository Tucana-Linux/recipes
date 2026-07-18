---
name: libplacebo
version: 7.360.1
src: https://github.com/haasn/libplacebo/archive/v{version}/libplacebo-{version}.tar.gz
depends: [libgcc, glslang, lcms, shaderc, libunwind, libvulkan, xxhash]
make_depends: [glad, mesa, jinja, markupsafe, setuptools, vulkan-headers]
---
# Get Package

# Build
sed -e '204a\    tree = ET.parse(xmlfile)'                 \
    -e 's/VkXML(ET.parse(xmlfile))/VkXML(tree.getroot())/' \
    -i src/vulkan/utils_gen.py
mkdir build
cd build
meson setup            \
      --prefix=/usr       \
      --buildtype=release \
      -D demos=false ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
