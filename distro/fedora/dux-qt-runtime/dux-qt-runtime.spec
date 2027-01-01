Name:           dux-qt-runtime
Version:        0.4.94
Release:        1%{?dist}
Summary:        Quickshell QML runtime as a shared library with a C entry point

License:        LGPL-3.0-only
URL:            https://github.com/duxlabs-dev/dux-qt-runtime
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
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
BuildRequires:  qt6-qtbase-private-devel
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
Conflicts:      %{name}-git
Conflicts:      dux-qt-base-git

%description
Quickshell QML runtime, built as libdux-qt-runtime.so. Exposes the quickshell
command line as dqr_main() so Go and C programs can embed it. QML modules are
compiled into the library.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig
Provides:       dux-qt-base-devel = %{version}-%{release}
Obsoletes:      dux-qt-base-devel < %{version}-%{release}
Conflicts:      %{name}-git-devel
Conflicts:      dux-qt-base-git-devel

%description    devel
Header and pkg-config file for linking against libdux-qt-runtime. Go consumers
use `#cgo pkg-config: dux-qt-runtime`.

%prep
%autosetup -n %{name}-%{version} -p1

%build
%cmake -GNinja \
        -DCMAKE_BUILD_TYPE=RelWithDebInfo \
        -DCMAKE_INSTALL_LIBDIR=%{_lib} \
        -DDISTRIBUTOR="Fedora COPR (%{name})" \
        -DGIT_REVISION="v%{version}"
%cmake_build

%install
%cmake_install

%files
%license LICENSE LICENSE-GPL
%doc README.md UPSTREAM.md
%{_libdir}/libdux-qt-runtime.so.0
%{_libdir}/libdux-qt-runtime.so.0.*
%{_datadir}/dux-qt-runtime/

%files devel
%doc BUILD.md
%{_includedir}/dux-qt-runtime/
%{_libdir}/libdux-qt-runtime.so
%{_libdir}/pkgconfig/dux-qt-runtime.pc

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

* Tue Dec 22 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.89-1
- update to 0.4.89

* Fri Dec 18 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.88-1
- update to 0.4.88

* Fri Dec 18 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.87-1
- update to 0.4.87

* Thu Dec 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.86-1
- update to 0.4.86

* Thu Dec 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.85-1
- update to 0.4.85
- drop the libdux-qt-base.so.0 compat library, removed upstream

* Thu Dec 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.84-1
- update to 0.4.84

* Wed Dec 16 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.83-1
- update to 0.4.83

* Tue Dec 15 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.4.82-1
- rename from dux-qt-base, keep the libdux-qt-base.so.0 compat library

* Mon Dec 14 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.81-1
- update to 0.4.81

* Sat Dec 12 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.80-1
- update to 0.4.80

* Sat Dec 12 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.79-2
- rebuild for qt6-qtbase-6.11.3-1.fc44 (f44), qt6-qtdeclarative-6.11.3-1.fc44
  (f44), qt6-qtwayland-6.11.3-1.fc44 (f44), qt6-qtbase-6.12.1-1.fc45 (f45),
  qt6-qtdeclarative-6.12.1-1.fc45 (f45), qt6-qtwayland-6.12.1-1.fc45 (f45)

* Fri Dec 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.79-1
- update to 0.4.79

* Fri Dec 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.78-1
- update to 0.4.78

* Wed Dec 09 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.77-4
- rebuild for qt6-qtbase-6.11.2-4.fc45 (f45)

* Tue Dec 08 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.77-3
- rebuild for qt6-qtbase-6.11.2-4.fc44 (f44)

* Sun Dec 06 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.77-2
- rebuild for qt6-qtbase-6.12.1-1.fc46 (rawhide),
  qt6-qtdeclarative-6.12.1-1.fc46 (rawhide), qt6-qtwayland-6.12.1-1.fc46
  (rawhide)

* Sun Dec 06 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.77-1
- update to 0.4.77

* Sun Dec 06 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.76-1
- update to 0.4.76

* Sat Dec 05 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.75-2
- rebuild for qt6-qtbase-6.12.0-2.fc46 (rawhide)

* Mon Nov 30 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.75-1
- update to 0.4.75

* Fri Nov 27 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.74-1
- update to 0.4.74

* Sun Nov 22 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.73-1
- update to 0.4.73

* Fri Nov 20 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.72-1
- update to 0.4.72

* Wed Nov 18 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.7.1-1
- update to 0.4.7.1

* Tue Nov 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.7-1
- update to 0.4.7

* Tue Nov 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.6-1
- update to 0.4.6

* Sun Nov 15 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.5-1
- update to 0.4.5

* Fri Nov 13 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.4-1
- update to 0.4.4

* Fri Nov 13 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.3-2
- rebuild for qt6-qtdeclarative-6.11.2-3.fc44 (f44)

* Fri Nov 13 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.3-1
- update to 0.4.3

* Thu Nov 12 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.2-1
- update to 0.4.2

* Thu Nov 12 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.1-2
- rebuild for qt6-qtdeclarative-6.11.2-3.fc45 (f45)

* Wed Nov 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.1-1
- update to 0.4.1

* Wed Nov 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.0-2
- rebuild for qt6-qtdeclarative-6.12.0-2.fc46 (rawhide)

* Wed Nov 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.0-1
- update to 0.4.0

* Wed Nov 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.9-1
- update to 0.3.9

* Wed Nov 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.8-1
- update to 0.3.8

* Tue Nov 10 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.7-1
- update to 0.3.7

* Tue Nov 10 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.6-1
- update to 0.3.6

* Tue Nov 10 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.5-1
- update to 0.3.5

* Sun Nov 08 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.4-1
- update to 0.3.4

* Fri Nov 06 2026 Avenge Media <AvengeMedia.US@gmail.com> - 0.3.2-1
- initial library packaging
