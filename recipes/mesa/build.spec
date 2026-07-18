---
name: mesa
version: 26.0.4
src: https://archive.mesa3d.org/mesa-{version}.tar.xz
depends: [spirv-tools, wayland-protocols, libva, libglvnd, llvm, libdrm, mako, xorg-libs, libvulkan, lm-sensors]
make_depends: [pyyaml, libunwind, wayland-protocols, libva, llvm, vulkan-headers, libvulkan, libdrm, mako, xorg-libs, glslang, meson, lm-sensors, zstd, libdrm, cmake, python-ply, libclc, rust-bindgen, cbindgen]
---
# Get Package

# Build
mkdir build
cd build

meson setup --prefix=/usr   \
    --buildtype=release     \
    -Dplatforms=x11,wayland \
    -Dgallium-drivers=r300,r600,radeonsi,nouveau,virgl,svga,i915,iris,crocus,zink,d3d12,llvmpipe \
    -Dvulkan-drivers=amd,intel,intel_hasvk,virtio \
    -Dvulkan-layers=device-select,intel-nullhw,overlay \
    -Degl=enabled \
    -Dgallium-extra-hud=true  \
    -Dgallium-va=enabled \
    -Dgbm=enabled \
    -Dgles1=disabled \
    -Dgles2=enabled \
    -Dglvnd=enabled  \
    -Dglx=dri \
    -Dlibunwind=enabled \
    -Dllvm=enabled \
    -Dlmsensors=enabled \
    -Dmicrosoft-clc=disabled \
    -Dvideo-codecs=h264dec,h264enc,h265dec,h265enc,vc1dec \
     ..             

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
install -v -dm755 $PKG_DIR/usr/share/doc/mesa
cp -rfv ../docs/*  $PKG_DIR/usr/share/doc/mesa
