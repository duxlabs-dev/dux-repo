# dux-qt-runtime git snapshots (openSUSE/OBS). Conflicts with stable libdux-qt-runtime0; packages that need the runtime accept either one.
# Source tarball and Version are prepared by obs-build-opensuse.sh.

%global sover 0
%global libname libdux-qt-runtime%{sover}-git
%global __requires_exclude_from ^%{_datadir}/dux-qt-runtime/qml/.*$

Name:           dux-qt-runtime-git
Version:        0.3.2+git913.032cf5ee
Release:        1%{?dist}
Summary:        Quickshell QML runtime as a shared library with a C entry point (git)

License:        LGPL-3.0-only
URL:            https://github.com/duxlabs-dev/dux-qt-runtime
Source0:        dux-qt-runtime-git-source.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  cmake(Qt6Core) >= 6.8.0
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:  cmake(Qt6ShaderTools)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  qt6-base-private-devel
BuildRequires:  qt6-declarative-private-devel
BuildRequires:  qt6-waylandclient-private-devel
BuildRequires:  cli11-devel
BuildRequires:  cpptrace-devel
BuildRequires:  libdwarf-devel
BuildRequires:  libzstd-devel
BuildRequires:  spirv-tools
BuildRequires:  vulkan-headers
BuildRequires:  wayland-devel
BuildRequires:  wayland-protocols-devel >= 1.41
BuildRequires:  Mesa-libEGL-devel
BuildRequires:  libgbm-devel
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(pam)
BuildRequires:  pkgconfig(polkit-agent-1)
BuildRequires:  pkgconfig(polkit-gobject-1)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xkbcommon)

%description
Quickshell QML runtime, built as libdux-qt-runtime.so from the master branch.
Exposes the quickshell command line as dqr_main() so Go and C programs can
embed it. QML modules are compiled into the library.

%package -n %{libname}
Summary:        Quickshell QML runtime shared library (git)
Requires:       qt6-wayland
Recommends:     qt6-svg-imports
Conflicts:      libdux-qt-runtime%{sover}
Provides:       libdux-qt-base%{sover}-git = %{version}-%{release}
Obsoletes:      libdux-qt-base%{sover}-git < %{version}-%{release}
Conflicts:      libdux-qt-base%{sover}

%description -n %{libname}
Quickshell QML runtime, built as libdux-qt-runtime.so from the master branch.
Exposes the quickshell command line as dqr_main() so Go and C programs can
embed it. QML modules are compiled into the library. Also ships
libdux-qt-base.so.0, which forwards the old dqb_* entry points so programs
built against dux-qt-base keep working.

%package        devel
Summary:        Development files for %{name}
Requires:       %{libname} = %{version}-%{release}
Requires:       pkgconfig
Conflicts:      dux-qt-runtime-devel
Provides:       dux-qt-base-git-devel = %{version}-%{release}
Obsoletes:      dux-qt-base-git-devel < %{version}-%{release}
Conflicts:      dux-qt-base-devel

%description    devel
Header and pkg-config file for linking against libdux-qt-runtime. Go consumers
use `#cgo pkg-config: dux-qt-runtime`.

%prep
%setup -q -n dux-qt-runtime-git-source

%build
COMMIT=$(echo "%{version}" | sed 's/.*+git[0-9]*\.//')
cmake -GNinja -B build \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DCMAKE_INSTALL_LIBDIR=%{_lib} \
    -DDISTRIBUTOR="openSUSE OBS (%{name})" \
    -DGIT_REVISION="${COMMIT:-unknown}"
cmake --build build

%install
DESTDIR=%{buildroot} cmake --install build

%post -n %{libname} -p /sbin/ldconfig
%postun -n %{libname} -p /sbin/ldconfig

%files -n %{libname}
%license LICENSE LICENSE-GPL
%doc README.md UPSTREAM.md
%{_libdir}/libdux-qt-runtime.so.%{sover}
%{_libdir}/libdux-qt-runtime.so.%{sover}.*
%{_libdir}/libdux-qt-base.so.%{sover}
%{_datadir}/dux-qt-runtime/

%files devel
%doc BUILD.md
%{_includedir}/dux-qt-runtime/
%{_libdir}/libdux-qt-runtime.so
%{_libdir}/pkgconfig/dux-qt-runtime.pc

%changelog
* Sat Nov 07 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.3.2+git913.032cf5ee-1
- initial git snapshot packaging
