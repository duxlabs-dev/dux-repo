# dux-qt-runtime for RHEL, Rocky and Alma 10, whose Qt lags the CentOS Stream 10 that epel-10 chroots build on.
# Raise qt_next one minor when the latest EL 10 release ships a newer Qt.
%global qt_next     6.11

Name:           dux-qt-runtime-el10
Version:        0.4.94
Release:        1%{?dist}
Summary:        Quickshell QML runtime as a shared library with a C entry point (EL 10 releases)

License:        LGPL-3.0-only
URL:            https://github.com/duxlabs-dev/dux-qt-runtime
Source0:        %{url}/archive/v%{version}/dux-qt-runtime-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
BuildRequires:  pkgconfig
# Package names, not cmake(): dnf ignores the version limit on those and picks the newest Qt
BuildRequires:  qt6-qtbase-devel < %{qt_next}
BuildRequires:  qt6-qtbase-private-devel < %{qt_next}
BuildRequires:  qt6-qtdeclarative-devel < %{qt_next}
BuildRequires:  qt6-qtshadertools-devel < %{qt_next}
BuildRequires:  pkgconfig(CLI11)
BuildRequires:  cpptrace-devel
BuildRequires:  libdwarf-devel
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(pam)
BuildRequires:  pkgconfig(polkit-agent-1)
BuildRequires:  pkgconfig(polkit-gobject-1)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols) >= 1.41
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  spirv-tools
BuildRequires:  vulkan-headers
BuildRequires:  wayland-devel

Requires:       qt6-qtwayland%{?_isa}
Recommends:     qt6-qtsvg%{?_isa}

Provides:       dux-qt-base = %{version}-%{release}
Obsoletes:      dux-qt-base < %{version}-%{release}
Provides:       dux-qt-runtime = %{version}-%{release}
Provides:       dux-qt-runtime%{?_isa} = %{version}-%{release}
Conflicts:      dux-qt-runtime
Conflicts:      dux-qt-runtime-git
Conflicts:      dux-qt-base-git
# Stream has the newer Qt and uses dux-qt-runtime
Conflicts:      centos-stream-release

%description
Quickshell QML runtime, built as libdux-qt-runtime.so. Exposes the quickshell
command line as dqr_main() so Go and C programs can embed it. QML modules are
compiled into the library.

This build is for RHEL, Rocky Linux and AlmaLinux 10. CentOS Stream 10 uses
dux-qt-runtime.

%prep
%autosetup -n dux-qt-runtime-%{version} -p1

%build
%cmake -GNinja \
        -DCMAKE_BUILD_TYPE=RelWithDebInfo \
        -DCMAKE_INSTALL_LIBDIR=%{_lib} \
        -DDISTRIBUTOR="Fedora COPR (%{name})" \
        -DGIT_REVISION="v%{version}"
%cmake_build

%install
%cmake_install
rm -r %{buildroot}%{_includedir}/dux-qt-runtime
rm %{buildroot}%{_libdir}/libdux-qt-runtime.so %{buildroot}%{_libdir}/pkgconfig/dux-qt-runtime.pc

%files
%license LICENSE LICENSE-GPL
%doc README.md UPSTREAM.md
%{_libdir}/libdux-qt-runtime.so.0
%{_libdir}/libdux-qt-runtime.so.0.*
%{_datadir}/dux-qt-runtime/

%changelog
* Fri Jan 01 2027 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.94-1
- update to 0.4.94

* Wed Dec 30 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.93-1
- update to 0.4.93

* Tue Dec 29 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.92-1
- update to 0.4.92

* Mon Dec 28 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.91-1
- update to 0.4.91

* Thu Dec 24 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.90-1
- update to 0.4.90

* Wed Dec 23 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.4.89-1
- build against the Qt of the latest EL 10 release
