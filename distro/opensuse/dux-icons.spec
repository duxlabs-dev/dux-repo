%global debug_package %{nil}

Name:           dux-icons
Version:        0.3.0
Release:        1%{?dist}
Summary:        Icon theme generator that follows your Material colors

# Material Symbols marks in src/own/ are Apache-2.0 (see NOTICE)
License:        MIT AND Apache-2.0
URL:            https://github.com/duxlabs-dev/dux-icons
Source0:        dux-icons-%{version}.tar.gz

BuildRequires:  go >= 1.23
BuildRequires:  make

# Fallback theme for names Dux Icons does not draw; branding packages must not be hard-required
Recommends:     hicolor-icon-theme

%description
Dux Icons builds a standard icon theme of SVG icons from the desktop's
Material colors: each installed app's own icon framed on a common badge, plus
folders, places and file types drawn for the theme. DMS rebuilds it on every
wallpaper or theme change; elsewhere run dux-icons with the colors to use.

%prep
%setup -q -n dux-icons-%{version}

%build
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
CGO_ENABLED=0 go build -ldflags="-s -w" -o bin/dux-icons ./cmd/dux-icons

%install
install -Dm755 bin/dux-icons %{buildroot}%{_bindir}/dux-icons

%check
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
CGO_ENABLED=0 make test

%files
%license LICENSE NOTICE
%doc README.md
%{_bindir}/dux-icons

%changelog
* Sat Dec 05 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.3.0-1
- update to 0.3.0
- Build the Go rewrite: arch-specific single binary, no Python runtime

* Fri Nov 20 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.1.3-1
- Initial stable package
