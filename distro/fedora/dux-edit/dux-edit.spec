%global debug_package %{nil}

Name:               dux-edit
Version:            2.2.2
Release:            1%{?dist}
Summary:            Text and document editor for the Dux Labs desktop

License:            MIT
URL:                https://github.com/duxlabs-dev/dux-edit
# Release tarball ships the dux-qml-common submodule and vendored Go modules
Source0:            %{url}/releases/download/v%{version}/dedit-%{version}.tar.gz

BuildRequires:      golang
BuildRequires:      make

Requires:          (dux-qt-runtime >= 0.4.3 or dux-qt-runtime-git >= 0.4.3)
Recommends:        dux-qt-runtime
Requires:          qt6-qtdeclarative
Recommends:        polkit
Recommends:        hunspell
Recommends:        hunspell-en-US

Conflicts:         dux-edit-git
Provides:          dedit = %{version}-%{release}

%description
Dux Edit is a text and document editor for Wayland that sits between a
scratchpad and an IDE: tabs, drafts that survive a restart, crash recovery,
syntax highlighting colored from the desktop theme, Markdown preview,
spellcheck and saving root-owned files through polkit. A Go core does the
document work and carries its own QML UI, run on dux-qt-runtime.

%prep
%autosetup -n dedit-%{version} -p1

%build
export GOTOOLCHAIN=auto
export GOFLAGS="-buildmode=pie -trimpath -mod=vendor -modcacherw"
export BUILD_TIME="$(date -u '+%%Y-%%m-%%d_%%H:%%M:%%S')"

# Embed the quickshell UI and build it into the binary.
make -C core sync-shell

cd core
CGO_ENABLED=0 go build \
    -tags withshell \
    -ldflags="-s -w -X main.Version=%{version} -X main.BuildTime=${BUILD_TIME}" \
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
%doc README.md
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
* Wed Dec 30 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 2.2.2-1
- update to 2.2.2

* Fri Dec 18 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 2.2.1-1
- update to 2.2.1

* Thu Dec 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 2.2.0-1
- update to 2.2.0

* Thu Dec 17 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.2.6-1
- update to 0.2.6

* Wed Dec 16 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.2.5-1
- update to 0.2.5

* Tue Dec 15 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.2.4-1
- update to 0.2.4

* Sat Dec 12 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.2.3-1
- update to 0.2.3

* Tue Dec 01 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.2.2-1
- update to 0.2.2

* Mon Nov 30 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.2.1-1
- update to 0.2.1

* Mon Nov 30 2026 github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com> - 0.2.0-1
- update to 0.2.0

* Tue Nov 17 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.1.0-1
- Initial stable package
