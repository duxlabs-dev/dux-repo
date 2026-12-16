%global debug_package %{nil}

Name:           dux-edit-git
Version:        0.1.0+git15.67ad782e
Release:        1%{?dist}
Summary:        Text and document editor for the Dux Labs desktop (git)

License:        MIT
URL:            https://github.com/duxlabs-dev/dux-edit
Source0:        dux-edit.tar.gz

BuildRequires:  make

Requires:       (libdux-qt-runtime0-git or libdux-qt-runtime0)
Recommends:     libdux-qt-runtime0-git
Requires:       libQt6Quick6
Recommends:     polkit
Recommends:     hunspell
Recommends:     myspell-en_US

Conflicts:      dux-edit
Provides:       dedit = %{version}-%{release}

%description
Dux Edit is a text and document editor for Wayland that sits between a
scratchpad and an IDE: tabs, drafts that survive a restart, crash recovery,
syntax highlighting colored from the desktop theme, Markdown preview,
spellcheck and saving root-owned files through polkit. A Go core does the
document work and carries its own QML UI, run on dux-qt-runtime.

This is the git development package built from upstream master.

%prep
%setup -q -n dux-edit

%build
# OBS has no network; distro Go may be older than go.mod requires (e.g. 16.1, Debian 13).
# Use the Go toolchain bundled into the source tarball at OBS prep time.
case "$(uname -m)" in
    x86_64) GO_HOST_ARCH=amd64 ;;
    aarch64) GO_HOST_ARCH=arm64 ;;
    *) echo "unsupported architecture: $(uname -m)"; exit 1 ;;
esac
export PATH="$(pwd)/.go-toolchain/${GO_HOST_ARCH}/go/bin:${PATH}"
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=vendor -modcacherw"
export VERSION="%{version}"
export BUILD_TIME="$(date -u '+%%Y-%%m-%%d_%%H:%%M:%%S')"
export COMMIT="$(echo %{version} | sed -n 's/.*\.\([a-f0-9]\{8\}\)$/\1/p')"

# Embed the quickshell UI and build it into the binary.
make -C core sync-shell

cd core
CGO_ENABLED=0 go build \
    -tags withshell \
    -ldflags="-s -w -X main.Version=${VERSION} -X main.BuildTime=${BUILD_TIME} -X main.Commit=${COMMIT}" \
    -o ../dedit ./cmd/dedit
cd ..

mkdir -p completions
./dedit completion bash > completions/dedit
./dedit completion zsh > completions/_dedit
./dedit completion fish > completions/dedit.fish

%install
install -Dm755 dedit %{buildroot}%{_bindir}/dedit

install -Dm644 assets/dev.duxlabs.edit.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/dev.duxlabs.edit.svg

install -Dm644 assets/dev.duxlabs.edit.desktop \
    %{buildroot}%{_datadir}/applications/dev.duxlabs.edit.desktop

install -Dm644 assets/dev.duxlabs.edit.metainfo.xml \
    %{buildroot}%{_datadir}/metainfo/dev.duxlabs.edit.metainfo.xml

install -Dm644 assets/dev.duxlabs.edit.policy \
    %{buildroot}%{_datadir}/polkit-1/actions/dev.duxlabs.edit.policy

install -Dm644 completions/dedit \
    %{buildroot}%{_datadir}/bash-completion/completions/dedit
install -Dm644 completions/_dedit \
    %{buildroot}%{_datadir}/zsh/site-functions/_dedit
install -Dm644 completions/dedit.fish \
    %{buildroot}%{_datadir}/fish/vendor_completions.d/dedit.fish

%files
%license LICENSE
%{_bindir}/dedit
%{_datadir}/applications/dev.duxlabs.edit.desktop
%{_datadir}/metainfo/dev.duxlabs.edit.metainfo.xml
%dir %{_datadir}/polkit-1
%dir %{_datadir}/polkit-1/actions
%{_datadir}/polkit-1/actions/dev.duxlabs.edit.policy
%dir %{_datadir}/icons/hicolor
%dir %{_datadir}/icons/hicolor/scalable
%dir %{_datadir}/icons/hicolor/scalable/apps
%{_datadir}/icons/hicolor/scalable/apps/dev.duxlabs.edit.svg
%dir %{_datadir}/bash-completion
%dir %{_datadir}/bash-completion/completions
%{_datadir}/bash-completion/completions/dedit
%dir %{_datadir}/zsh
%dir %{_datadir}/zsh/site-functions
%{_datadir}/zsh/site-functions/_dedit
%dir %{_datadir}/fish
%dir %{_datadir}/fish/vendor_completions.d
%{_datadir}/fish/vendor_completions.d/dedit.fish

%changelog
* Wed Nov 18 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.1.0+git15.67ad782e-1
- Initial git package (commit 67ad782e)
