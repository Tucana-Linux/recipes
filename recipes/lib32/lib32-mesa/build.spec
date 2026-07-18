---
name: lib32-mesa
version: 26.0.4
src: https://archive.mesa3d.org/mesa-{version}.tar.xz
depends: [lib32-lm-sensors, lib32-libelf, lib32-llvm, lib32-libdrm, mako, lib32-xorg-libs, lib32-libvulkan, mesa, lib32-libglvnd, lib32-wayland]
make_depends: [lib32-clang, lib32-spirv-llvm-translator, libva, llvm, libvdpau, libdrm, libclc, mako, xorg-libs, glslang, meson, lm-sensors, zstd, libdrm, cmake]
---
# Get Package

# Build
export CC+="gcc -m32" 
export CXX+="g++ -m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build

cat >crossfile.ini <<END
[binaries]
llvm-config = '/usr/bin/llvm-config32'
END

meson setup --prefix=/usr   \
      --native-file crossfile.ini \
      --buildtype=release      \
      -Dplatforms=x11,wayland \
      -Dgallium-drivers=r300,r600,radeonsi,nouveau,virgl,svga,iris,crocus,zink,d3d12,i915,llvmpipe \
      -Dglx=dri               \
      -Degl=enabled \
      -Dglvnd=enabled \
      -Dllvm=enabled \
      -Dlibunwind=disabled  \
      -Dgallium-va=enabled \
      -Dvideo-codecs=vc1dec,h264dec,h264enc,h265dec,h265enc \
      -Dvalgrind=disabled     \
      -Dvulkan-drivers=amd,intel,intel_hasvk \
      -Dvulkan-layers=device-select,intel-nullhw,overlay \
       --libdir=/usr/lib32 \
      ..             

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
mkdir -p $PKG_DIR/usr/share/vulkan/icd.d
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
cp -Rv DESTDIR/usr/share/vulkan/icd.d/* $PKG_DIR/usr/share/vulkan/icd.d
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
