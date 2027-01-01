# dux-qt-runtime git snapshots (Fedora/Copr). Conflicts with stable dux-qt-runtime; packages that need the runtime accept either one.
# %%global commit/commits/snapdate/tag are rewritten by copr-update.sh; tag is one patch above the latest stable release.

%global commit      54377e8a5b40970fe1b5bb8c2239733743a8e31e
%global commits     1088
%global snapdate    20270101
%global tag         0.4.95

Name:           dux-qt-runtime-git
Version:        %{tag}^%{commits}.git%(c=%{commit}; echo ${c:0:7})
Release:        1%{?dist}
Summary:        Quickshell QML runtime as a shared library with a C entry point (git)

License:        LGPL-3.0-only
URL:            https://github.com/duxlabs-dev/dux-qt-runtime
Source0:        %{url}/archive/%{commit}/dux-qt-runtime-%{commit}.tar.gz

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

Provides:       dux-qt-base-git = %{version}-%{release}
Obsoletes:      dux-qt-base-git < %{version}-%{release}
Conflicts:      dux-qt-runtime
Conflicts:      dux-qt-base

%description
Quickshell QML runtime, built as libdux-qt-runtime.so from the master branch.
Exposes the quickshell command line as dqr_main() so Go and C programs can
embed it. QML modules are compiled into the library.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig
Provides:       dux-qt-base-git-devel = %{version}-%{release}
Obsoletes:      dux-qt-base-git-devel < %{version}-%{release}
Conflicts:      dux-qt-runtime-devel
Conflicts:      dux-qt-base-devel

%description    devel
Header and pkg-config file for linking against libdux-qt-runtime. Go consumers
use `#cgo pkg-config: dux-qt-runtime`.

%prep
%autosetup -n dux-qt-runtime-%{commit} -p1

%build
%cmake -GNinja \
        -DCMAKE_BUILD_TYPE=RelWithDebInfo \
        -DCMAKE_INSTALL_LIBDIR=%{_lib} \
        -DDISTRIBUTOR="Fedora COPR (%{name})" \
        -DGIT_REVISION="%{commit}"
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
* Fri Jan 01 2027 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.95^1088.git54377e8-1
- update to 0.4.95^1088.git54377e8

* Thu Dec 31 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.94^1086.git3ce0ef6-1
- update to 0.4.94^1086.git3ce0ef6

* Wed Dec 30 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.94^1084.git7f7187f-1
- update to 0.4.94^1084.git7f7187f

* Wed Dec 30 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.94^1083.git46e7e9d-1
- update to 0.4.94^1083.git46e7e9d

* Tue Dec 29 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.93^1081.git902c5f9-1
- update to 0.4.93^1081.git902c5f9

* Tue Dec 29 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.92^1080.git970c38c-1
- update to 0.4.92^1080.git970c38c

* Mon Dec 28 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.92^1079.gitd2fafd2-1
- update to 0.4.92^1079.gitd2fafd2

* Mon Dec 28 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.91^1073.git51a3ab8-1
- update to 0.4.91^1073.git51a3ab8

* Sun Dec 27 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.91^1072.git656bb3e-1
- update to 0.4.91^1072.git656bb3e

* Sun Dec 27 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.91^1065.git85447e1-1
- update to 0.4.91^1065.git85447e1

* Sun Dec 27 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.91^1064.gitd0ae801-1
- update to 0.4.91^1064.gitd0ae801

* Sat Dec 26 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.91^1063.git528880a-1
- update to 0.4.91^1063.git528880a

* Fri Dec 25 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.91^1062.git5f7d3b3-1
- update to 0.4.91^1062.git5f7d3b3

* Thu Dec 24 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.91^1060.git30f12c7-1
- update to 0.4.91^1060.git30f12c7

* Wed Dec 23 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.90^1058.git16ff512-1
- update to 0.4.90^1058.git16ff512

* Wed Dec 23 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.90^1057.git7f84b7e-1
- update to 0.4.90^1057.git7f84b7e

* Wed Dec 23 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.90^1056.gitcdb9026-1
- update to 0.4.90^1056.gitcdb9026

* Tue Dec 22 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.90^1049.gite2db87e-1
- update to 0.4.90^1049.gite2db87e

* Tue Dec 22 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.89^1043.gitd7f9923-1
- update to 0.4.89^1043.gitd7f9923

* Mon Dec 21 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.89^1040.git9aa8c18-1
- update to 0.4.89^1040.git9aa8c18

* Fri Dec 18 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.89^1037.gitf87837a-1
- update to 0.4.89^1037.gitf87837a

* Fri Dec 18 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.88^1035.git9883f70-1
- update to 0.4.88^1035.git9883f70

* Fri Dec 18 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.87^1033.git7afe57f-1
- update to 0.4.87^1033.git7afe57f

* Thu Dec 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.87^1032.git113cb71-1
- update to 0.4.87^1032.git113cb71

* Thu Dec 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.86^1031.git3c2ea91-1
- update to 0.4.86^1031.git3c2ea91

* Thu Dec 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.85^1029.git6fb3364-1
- update to 0.4.85^1029.git6fb3364

* Thu Dec 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.84^1028.git5e19a08-1
- update to 0.4.84^1028.git5e19a08

* Wed Dec 16 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.84^1009.git908e84c-1
- update to 0.4.84^1009.git908e84c

* Tue Dec 15 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.82^1004.git12a2de6-1
- update to 0.4.82^1004.git12a2de6

* Mon Dec 14 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.82^1003.gitea3d793-1
- update to 0.4.82^1003.gitea3d793

* Sat Dec 12 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.81^1001.gitbd5007c-1
- update to 0.4.81^1001.gitbd5007c

* Sat Dec 12 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.80^999.gitd62b1ad-2
- rebuild for qt6-qtbase-6.11.3-1.fc44 (f44), qt6-qtdeclarative-6.11.3-1.fc44
  (f44), qt6-qtwayland-6.11.3-1.fc44 (f44), qt6-qtbase-6.12.1-1.fc45 (f45),
  qt6-qtdeclarative-6.12.1-1.fc45 (f45), qt6-qtwayland-6.12.1-1.fc45 (f45)

* Fri Dec 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.80^999.gitd62b1ad-1
- update to 0.4.80^999.gitd62b1ad

* Fri Dec 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.79^996.git56cc551-1
- update to 0.4.79^996.git56cc551

* Fri Dec 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.78^994.gitd02219b-1
- update to 0.4.78^994.gitd02219b

* Fri Dec 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.78^993.git17eca70-1
- update to 0.4.78^993.git17eca70

* Wed Dec 09 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.78^991.git5045e5a-1
- update to 0.4.78^991.git5045e5a

* Wed Dec 09 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.78^990.git937fcdb-4
- rebuild for qt6-qtbase-6.11.2-4.fc45 (f45)

* Tue Dec 08 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.78^990.git937fcdb-3
- rebuild for qt6-qtbase-6.11.2-4.fc44 (f44)

* Mon Dec 07 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.78^990.git937fcdb-1
- update to 0.4.78^990.git937fcdb

* Sun Dec 06 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.78^988.git6c2af17-2
- rebuild for qt6-qtbase-6.12.1-1.fc46 (rawhide),
  qt6-qtdeclarative-6.12.1-1.fc46 (rawhide), qt6-qtwayland-6.12.1-1.fc46
  (rawhide)

* Sun Dec 06 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.78^988.git6c2af17-1
- update to 0.4.78^988.git6c2af17

* Sun Dec 06 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.77^986.gitfd3f447-1
- update to 0.4.77^986.gitfd3f447

* Sat Dec 05 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.76^983.gitf6514df-2
- rebuild for qt6-qtbase-6.12.0-2.fc46 (rawhide)

* Mon Nov 30 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.76^983.gitf6514df-1
- update to 0.4.76^983.gitf6514df

* Sun Nov 29 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.75^981.git6579f42-1
- update to 0.4.75^981.git6579f42

* Sat Nov 28 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.75^980.git053a45d-1
- update to 0.4.75^980.git053a45d

* Sat Nov 28 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.75^979.git8fe0fab-1
- update to 0.4.75^979.git8fe0fab

* Fri Nov 27 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.75^978.git3a8054f-1
- update to 0.4.75^978.git3a8054f

* Fri Nov 27 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.74^969.gitbdefeaa-1
- update to 0.4.74^969.gitbdefeaa

* Wed Nov 25 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.74^968.git710bf79-1
- update to 0.4.74^968.git710bf79

* Wed Nov 25 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.74^967.git1f768a3-1
- update to 0.4.74^967.git1f768a3

* Sun Nov 22 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.74^966.git0ea003e-1
- update to 0.4.74^966.git0ea003e

* Sat Nov 21 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.73^965.git43b158f-1
- update to 0.4.73^965.git43b158f

* Fri Nov 20 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.73^963.gitff6ffc4-1
- update to 0.4.73^963.gitff6ffc4

* Fri Nov 20 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.73^962.git75d4524-1
- update to 0.4.73^962.git75d4524

* Fri Nov 20 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.7.1^960.git0ed1bfd-1
- update to 0.4.7.1^960.git0ed1bfd

* Thu Nov 19 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.7.1^959.git54bd060-1
- update to 0.4.7.1^959.git54bd060

* Wed Nov 18 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.7.1^958.gitcd7f727-1
- update to 0.4.7.1^958.gitcd7f727

* Wed Nov 18 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.7.1^957.git6e0d766-1
- update to 0.4.7.1^957.git6e0d766

* Wed Nov 18 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.8^955.gitf7e8816-1
- update to 0.4.8^955.gitf7e8816

* Tue Nov 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.8^953.git8a8c694-1
- update to 0.4.8^953.git8a8c694

* Tue Nov 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.7^951.git070a588-1
- update to 0.4.7^951.git070a588

* Mon Nov 16 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.6^949.git429ec2b-1
- update to 0.4.6^949.git429ec2b

* Sun Nov 15 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.6^948.giteddabb1-1
- update to 0.4.6^948.giteddabb1

* Fri Nov 13 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.5^946.git7734c4c-1
- update to 0.4.5^946.git7734c4c

* Fri Nov 13 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.4^945.gita879ec6-2
- rebuild for qt6-qtdeclarative-6.11.2-3.fc44 (f44)

* Fri Nov 13 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.4^945.gita879ec6-1
- update to 0.4.4^945.gita879ec6

* Fri Nov 13 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.3^942.git00aac06-1
- update to 0.4.3^942.git00aac06

* Thu Nov 12 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.3^941.git53c2830-1
- update to 0.4.3^941.git53c2830

* Thu Nov 12 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.2^939.gitc15e6fc-2
- rebuild for qt6-qtdeclarative-6.11.2-3.fc45 (f45)

* Wed Nov 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.2^939.gitc15e6fc-1
- update to 0.4.2^939.gitc15e6fc

* Wed Nov 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.1^938.gite201265-2
- rebuild for qt6-qtdeclarative-6.12.0-2.fc46 (rawhide)

* Wed Nov 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.1^938.gite201265-1
- update to 0.4.1^938.gite201265

* Wed Nov 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.10^936.git5f41fd5-1
- update to 0.3.10^936.git5f41fd5

* Wed Nov 11 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.9^935.git549921b-1
- update to 0.3.9^935.git549921b

* Tue Nov 10 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.8^934.git2015943-1
- update to 0.3.8^934.git2015943

* Tue Nov 10 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.8^933.gitcabe723-1
- update to 0.3.8^933.gitcabe723

* Tue Nov 10 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.6^930.git6a3a736-1
- update to 0.3.6^930.git6a3a736

* Tue Nov 10 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.6^927.git93a1772-1
- update to 0.3.6^927.git93a1772

* Mon Nov 09 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.5^921.git73f963e-1
- update to 0.3.5^921.git73f963e

* Sun Nov 08 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.5^920.gitdbeec85-1
- update to 0.3.5^920.gitdbeec85

* Sun Nov 08 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.5^919.gita496d89-1
- update to 0.3.5^919.gita496d89

* Sat Nov 07 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.3^917.git64ec3a8-1
- update to 0.3.3^917.git64ec3a8

* Sat Nov 07 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.3^916.git67f3cc6-1
- update to 0.3.3^916.git67f3cc6

* Sat Nov 07 2026 Avenge Media <AvengeMedia.US@gmail.com> - 0.3.3^897.git032cf5e-1
- initial git snapshot packaging
