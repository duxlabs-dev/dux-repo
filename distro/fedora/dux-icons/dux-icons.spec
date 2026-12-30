%global debug_package %{nil}

Name:               dux-icons
Version:            2.2.2
Release:            1%{?dist}
Summary:            Icon theme generator that follows your Material colors

# Material Symbols marks in src/own/ are Apache-2.0 (see NOTICE)
License:            MIT AND Apache-2.0
URL:                https://github.com/duxlabs-dev/dux-icons
Source0:            %{url}/archive/v%{version}/dux-icons-%{version}.tar.gz

BuildRequires:      golang >= 1.23
BuildRequires:      make

Requires:           hicolor-icon-theme

%description
Dux Icons builds a standard icon theme of SVG icons from the desktop's
Material colors: each installed app's own icon framed on a common badge, plus
folders, places and file types drawn for the theme. DMS rebuilds it on every
wallpaper or theme change; elsewhere run dux-icons with the colors to use.

%prep
%autosetup -n dux-icons-%{version} -p1

%build
export GOTOOLCHAIN=auto
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
CGO_ENABLED=0 go build -ldflags="-s -w" -o bin/dux-icons ./cmd/dux-icons

%install
install -Dm755 bin/dux-icons %{buildroot}%{_bindir}/dux-icons

%check
export GOTOOLCHAIN=auto
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
CGO_ENABLED=0 make test

%files
%license LICENSE NOTICE
%doc README.md
%{_bindir}/dux-icons

%changelog
* Wed Dec 30 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 2.2.2-1
- update to 2.2.2

* Mon Dec 21 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 2.2.1-1
- update to 2.2.1

* Fri Dec 18 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 2.2.0-1
- update to 2.2.0

* Tue Dec 15 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.1-1
- update to 0.4.1

* Mon Dec 14 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.4.0-1
- update to 0.4.0

* Sun Dec 06 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.2-1
- update to 0.3.2

* Sun Dec 06 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.3.1-1
- update to 0.3.1

* Sat Dec 05 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.3.0-1
- update to 0.3.0
- Build the Go rewrite: arch-specific single binary, no Python runtime

* Sun Nov 22 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.2.0-1
- update to 0.2.0

* Fri Nov 20 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.1.3-1
- Initial stable package
