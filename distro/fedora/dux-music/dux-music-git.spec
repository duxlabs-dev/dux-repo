%global debug_package %{nil}

%global commit      ca9954ad994c58d414dcc2e59a15de1ade9de106
%global commits     577
%global snapdate    20270101
%global tag         0.2.1
# dux-qml-common submodule commit for %%{commit} (GitHub archives ship submodules empty)
%global common_commit ea26fe53eb3ab0d1ceb3b72c9bc12fe4b528cacc

Name:               dux-music-git
Version:            %{tag}+git%{commits}.%(c=%{commit}; echo ${c:0:8})
Release:            1%{?dist}
Summary:            Music player for local files, music servers and YouTube Music (git)

# MIT itself; the rest covers the Go modules, TagLib and the fonts built into the binary
License:            MIT AND Apache-2.0 AND BSD-3-Clause AND LGPL-2.1-only AND OFL-1.1 AND Unlicense
URL:                https://github.com/duxlabs-dev/dux-music
Source0:            %{url}/archive/%{commit}/dux-music-%{commit}.tar.gz
Source1:            https://github.com/duxlabs-dev/dux-qml-common/archive/%{common_commit}/dux-qml-common-%{common_commit}.tar.gz

BuildRequires:      golang
BuildRequires:      git-core
BuildRequires:      make

Requires:          (dux-qt-runtime-git or dux-qt-runtime)
Recommends:        dux-qt-runtime-git
Requires:          qt6-qtdeclarative
Requires:          hicolor-icon-theme
# Plays through mpv when installed, else with a built-in player for fewer formats
Recommends:        mpv
Recommends:        (ffmpeg-free or ffmpeg)
# WebP covers and artist pictures
Recommends:        qt6-qtimageformats
Recommends:        xdg-utils
Suggests:          yt-dlp
Suggests:          pipewire-utils
Suggests:          wireplumber
Suggests:          gnome-keyring
Suggests:          google-noto-sans-cjk-vf-fonts

Conflicts:         dux-music
Provides:          dmusic = %{version}-%{release}

%description
Dux Music plays local files and streams from Navidrome, Subsonic, Jellyfin
and YouTube Music in one library, with synced lyrics, offline copies, gapless
playback, an equalizer and scrobbling. A Go daemon does the playback, through
mpv when it is installed, and carries its own QML UI, run on dux-qt-runtime.

This is the git development package built from upstream master.

%prep
%autosetup -n dux-music-%{commit} -p1
rm -rf dux-qml-common
tar -xzf %{SOURCE1}
mv dux-qml-common-%{common_commit} dux-qml-common

%build
export GOTOOLCHAIN=auto
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

# Embeds the UI, builds the binary and collects the bundled licenses.
make build QTRUNTIME=0 \
    VERSION="%{version}" \
    COMMIT="$(echo %{commit} | cut -c1-8)"

mkdir -p completions
core/bin/dmusic completion bash > completions/dmusic
core/bin/dmusic completion zsh > completions/_dmusic
core/bin/dmusic completion fish > completions/dmusic.fish

%install
make install QTRUNTIME=0 DESTDIR=%{buildroot} PREFIX=%{_prefix} \
    LICENSE_DIR=%{_licensedir}/%{name}

install -Dm644 completions/dmusic \
    %{buildroot}%{_datadir}/bash-completion/completions/dmusic
install -Dm644 completions/_dmusic \
    %{buildroot}%{_datadir}/zsh/site-functions/_dmusic
install -Dm644 completions/dmusic.fish \
    %{buildroot}%{_datadir}/fish/vendor_completions.d/dmusic.fish

%files
%dir %{_licensedir}/%{name}
%license %{_licensedir}/%{name}/LICENSE
%license %{_licensedir}/%{name}/THIRD_PARTY_LICENSES
%doc README.md
%{_bindir}/dmusic
%{_datadir}/applications/dev.duxlabs.music.desktop
%{_datadir}/metainfo/dev.duxlabs.music.metainfo.xml
%{_datadir}/icons/hicolor/scalable/apps/dev.duxlabs.music.svg
%dir %{_datadir}/bash-completion
%dir %{_datadir}/bash-completion/completions
%{_datadir}/bash-completion/completions/dmusic
%dir %{_datadir}/zsh
%dir %{_datadir}/zsh/site-functions
%{_datadir}/zsh/site-functions/_dmusic
%dir %{_datadir}/fish
%dir %{_datadir}/fish/vendor_completions.d
%{_datadir}/fish/vendor_completions.d/dmusic.fish

%changelog
* Wed Dec 30 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.1.2+git547.50268476-1
- Initial git package (commit 50268476)
