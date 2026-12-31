#!/usr/bin/env bash
# Trigger COPR builds for updated packages
set -euo pipefail

COPR_OWNER="${COPR_OWNER:-duxlabs}"
COPR_PROJECT="${COPR_PROJECT:-dux-repo}"
# The SCM default source method of the existing packages
COPR_CLONE_URL="https://github.com/duxlabs-dev/dux-repo.git"

if ! command -v copr-cli &> /dev/null; then
    echo "❌ copr-cli not found. Install with: sudo dnf install copr-cli" >&2
    exit 1
fi

if [[ ! -f ~/.config/copr ]]; then
    echo "❌ COPR configuration not found at ~/.config/copr" >&2
    exit 1
fi

# Chroots a package must never build in: Fedora ships these itself, or EL 10 libraries are too old
chroot_denylist() {
    case "$1" in
        greetd|gtk4-layer-shell|cava|alacritty|xwayland-satellite|dux-qt-runtime-el10) echo "fedora-*" ;;
        # 1.4 needs GTK >= 4.18 and libadwaita >= 1.7; EL 10 has 4.16 / 1.6
        ghostty) echo "epel-*,centos-stream-*" ;;
    esac
}

# Ensure the COPR package has a default SCM source method configured.
# build-package rebuilds rely on this; newly added packages may lack it,
# which fails with "doesn't have the default source method set".
# edit-package-scm updates an existing package; if it doesn't exist yet,
# fall back to add-package-scm. Idempotent and safe to re-run.
ensure_scm() {
    local package_name="$1"
    local spec_file="$2"
    local subdir spec denylist
    local scm_args=()

    subdir="$(dirname "$spec_file")"
    spec="$(basename "$spec_file")"
    denylist="$(chroot_denylist "$package_name")"

    scm_args=(
        --name "$package_name"
        --clone-url "$COPR_CLONE_URL"
        --subdir "$subdir"
        --spec "$spec"
        --type git
        --method rpkg
    )
    if [[ -n "$denylist" ]]; then
        scm_args+=(--chroot-denylist "$denylist")
    fi

    copr-cli edit-package-scm "$COPR_OWNER/$COPR_PROJECT" "${scm_args[@]}" \
    || copr-cli add-package-scm "$COPR_OWNER/$COPR_PROJECT" "${scm_args[@]}"
}

declare -A LEGACY_NAME=(
    [dux-gop]=dgop
    [dux-search]=danksearch
    [dux-calendar]=dankcalendar
    [dux-calendar-git]=dankcalendar-git
    [dux-greeter]=dms-greeter
    [dux-greeter-git]=dms-greeter-git
)
LEGACY_OWNER=avengemedia
# 2.2-era packages with no legacy twin, and the git snapshots that need dux-qt-runtime: the legacy owner never gets them
DUXLABS_ONLY=(dux-qt-runtime dux-qt-runtime-git dux-qt-runtime-el10 dux-files-git dux-edit dux-edit-git dux-music dux-music-git dux-icons dankcalendar-git dms-greeter-git)

duxlabs_only() {
    local name="$1" p
    for p in "${DUXLABS_ONLY[@]}"; do
        [[ "$p" == "$name" ]] && return 0
    done
    return 1
}

published_here() {
    local name="$1" new
    if [[ "$COPR_OWNER" == "$LEGACY_OWNER" ]]; then
        ! duxlabs_only "$name" && [[ -z "${LEGACY_NAME[$name]:-}" ]]
        return
    fi
    for new in "${!LEGACY_NAME[@]}"; do
        [[ "${LEGACY_NAME[$new]}" == "$name" ]] && return 1
    done
    return 0
}

# COPR_CHROOTS: optional space-separated chroot list, limits every build in this run
CHROOT_ARGS=()
for chroot in ${COPR_CHROOTS:-}; do
    CHROOT_ARGS+=(-r "$chroot")
done

BUILDS_ATTEMPTED=0
BUILDS_SKIPPED=0

trigger_build() {
    local package_name="$1"
    local spec_file="$2"

    if ! published_here "$package_name"; then
        echo "⏭️  Skipping $package_name: not published to $COPR_OWNER"
        BUILDS_SKIPPED=$((BUILDS_SKIPPED + 1))
        return 1
    fi
    BUILDS_ATTEMPTED=$((BUILDS_ATTEMPTED + 1))

    echo "📦 Building $package_name... ${COPR_CHROOTS:+(chroots: $COPR_CHROOTS)}"

    if ! ensure_scm "$package_name" "$spec_file"; then
        echo "   ❌ Failed to configure SCM default source" >&2
        return 1
    fi

    if copr-cli build-package "$COPR_OWNER/$COPR_PROJECT" \
        --name "$package_name" \
        --timeout 7200 \
        --nowait "${CHROOT_ARGS[@]}"; then
        return 0
    else
        echo "   ❌ Build trigger failed" >&2
        return 1
    fi
}

echo "🔍 Checking for changed spec files..."

# If MANUAL_PACKAGE is set, only build that package
if [[ -n "${MANUAL_PACKAGE:-}" ]]; then
    echo "📦 Manual package specified: $MANUAL_PACKAGE"
    FORCE_PACKAGE="$MANUAL_PACKAGE"
    [[ "$COPR_OWNER" == "$LEGACY_OWNER" ]] && FORCE_PACKAGE="${LEGACY_NAME[$MANUAL_PACKAGE]:-$MANUAL_PACKAGE}"
else
    FORCE_PACKAGE=""
fi

# COPR_SKIP_DIFF=true: HEAD is not a commit made by this run, so its diff is stale
# COPR_DIFF_BASE: commit the run started from, so pushed specs survive an auto-update commit on top
DIFF_BASE="${COPR_DIFF_BASE:-HEAD~1}"
git cat-file -e "$DIFF_BASE^{commit}" 2>/dev/null || DIFF_BASE=HEAD~1
if [[ "${COPR_SKIP_DIFF:-false}" == "true" ]]; then
    echo "ℹ️  Skipping $DIFF_BASE diff (no new commit in this run)"
    CHANGED_FILES=""
else
    echo "ℹ️  Comparing $DIFF_BASE..HEAD"
    CHANGED_FILES=$(git diff "$DIFF_BASE" HEAD --name-only 2>/dev/null || echo "")
fi

# Package build flags
BUILD_QUICKSHELL=false
BUILD_QUICKSHELL_GIT=false
BUILD_DUX_QT_RUNTIME=false
BUILD_DUX_QT_RUNTIME_GIT=false
BUILD_DUX_QT_RUNTIME_EL10=false
BUILD_DUX_GOP=false
BUILD_DGOP=false
BUILD_MATUGEN=false
BUILD_GHOSTTY=false
BUILD_MATERIAL_SYMBOLS=false
BUILD_DUX_SEARCH=false
BUILD_DUX_CALENDAR=false
BUILD_DUX_CALENDAR_GIT=false
BUILD_DANKSEARCH=false
BUILD_DANKCALENDAR=false
BUILD_DANKCALENDAR_GIT=false
BUILD_DUX_FILES=false
BUILD_DUX_FILES_GIT=false
BUILD_DUX_EDIT=false
BUILD_DUX_EDIT_GIT=false
BUILD_DUX_MUSIC=false
BUILD_DUX_MUSIC_GIT=false
BUILD_DUX_GREETER=false
BUILD_DUX_GREETER_GIT=false
BUILD_DUX_ICONS=false
BUILD_DMS_GREETER=false
BUILD_DMS_GREETER_GIT=false
BUILD_CLI11=false
BUILD_CPPTRACE=false
BUILD_QT6CT_KDE=false
BUILD_GREETD=false
BUILD_GTK4_LAYER_SHELL=false
BUILD_CAVA=false
BUILD_ALACRITTY=false
BUILD_XWAYLAND_SATELLITE=false

# Handle "all" as a special force-all-packages shortcut
if [[ "${FORCE_PACKAGE:-}" == "all" ]]; then
    echo "📦 Force-all: enabling builds for every package"
    BUILD_QUICKSHELL=true
    BUILD_QUICKSHELL_GIT=true
    BUILD_DUX_QT_RUNTIME=true
    BUILD_DUX_QT_RUNTIME_GIT=true
    BUILD_DUX_QT_RUNTIME_EL10=true
    BUILD_DUX_GOP=true
    BUILD_DGOP=true
    BUILD_MATUGEN=true
    BUILD_GHOSTTY=true
    BUILD_MATERIAL_SYMBOLS=true
    BUILD_DUX_SEARCH=true
    BUILD_DUX_CALENDAR=true
    BUILD_DUX_CALENDAR_GIT=true
    BUILD_DANKSEARCH=true
    BUILD_DANKCALENDAR=true
    BUILD_DANKCALENDAR_GIT=true
    BUILD_DUX_FILES=true
    BUILD_DUX_FILES_GIT=true
    BUILD_DUX_EDIT=true
    BUILD_DUX_EDIT_GIT=true
    BUILD_DUX_MUSIC=true
    BUILD_DUX_MUSIC_GIT=true
    BUILD_DUX_GREETER=true
    BUILD_DUX_GREETER_GIT=true
    BUILD_DUX_ICONS=true
    BUILD_DMS_GREETER=true
    BUILD_DMS_GREETER_GIT=true
    BUILD_CLI11=true
    BUILD_CPPTRACE=true
    BUILD_QT6CT_KDE=true
    BUILD_GREETD=true
    BUILD_GTK4_LAYER_SHELL=true
    BUILD_CAVA=true
    BUILD_ALACRITTY=true
    BUILD_XWAYLAND_SATELLITE=true
fi

# Check which specs changed (paths relative to repo root)
if echo "$CHANGED_FILES" | grep -q "distro/fedora/quickshell/quickshell.spec"; then
    BUILD_QUICKSHELL=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/quickshell/quickshell-git.spec"; then
    BUILD_QUICKSHELL_GIT=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-qt-runtime/dux-qt-runtime.spec"; then
    BUILD_DUX_QT_RUNTIME=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-qt-runtime/dux-qt-runtime-git.spec"; then
    BUILD_DUX_QT_RUNTIME_GIT=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-qt-runtime/dux-qt-runtime-el10.spec"; then
    BUILD_DUX_QT_RUNTIME_EL10=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-gop/dux-gop.spec"; then
    BUILD_DUX_GOP=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dgop/dgop.spec"; then
    BUILD_DGOP=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/matugen/matugen.spec"; then
    BUILD_MATUGEN=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/ghostty/ghostty.spec"; then
    BUILD_GHOSTTY=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/fonts/material-symbols-fonts.spec"; then
    BUILD_MATERIAL_SYMBOLS=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-search/dux-search.spec"; then
    BUILD_DUX_SEARCH=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-calendar/dux-calendar.spec"; then
    BUILD_DUX_CALENDAR=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-calendar/dux-calendar-git.spec"; then
    BUILD_DUX_CALENDAR=true
    BUILD_DUX_CALENDAR_GIT=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/danksearch/danksearch.spec"; then
    BUILD_DANKSEARCH=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dankcalendar/dankcalendar.spec"; then
    BUILD_DANKCALENDAR=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dankcalendar/dankcalendar-git.spec"; then
    BUILD_DANKCALENDAR=true
    BUILD_DANKCALENDAR_GIT=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-files/dux-files.spec"; then
    BUILD_DUX_FILES=true
fi

# Not the stable build too: it fails until dux-files has a release
if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-files/dux-files-git.spec"; then
    BUILD_DUX_FILES_GIT=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-edit/dux-edit.spec"; then
    BUILD_DUX_EDIT=true
fi

# Not the stable build too: it fails until dux-edit has a release
if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-edit/dux-edit-git.spec"; then
    BUILD_DUX_EDIT_GIT=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-music/dux-music.spec"; then
    BUILD_DUX_MUSIC=true
fi

# Not the stable build too: it waits for a release newer than 0.1.1
if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-music/dux-music-git.spec"; then
    BUILD_DUX_MUSIC_GIT=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-greeter/dux-greeter.spec"; then
    BUILD_DUX_GREETER=true
fi

# -git spec changes only rebuild -git (stable has its own spec)
if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-greeter/dux-greeter-git.spec"; then
    BUILD_DUX_GREETER_GIT=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dux-icons/dux-icons.spec"; then
    BUILD_DUX_ICONS=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dms-greeter/dms-greeter.spec"; then
    BUILD_DMS_GREETER=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/dms-greeter/dms-greeter-git.spec"; then
    BUILD_DMS_GREETER_GIT=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/cpptrace/cpptrace.spec"; then
    BUILD_CPPTRACE=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/cli11/cli11.spec"; then
    BUILD_CLI11=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/qt6ct-kde/qt6ct-kde.spec"; then
    BUILD_QT6CT_KDE=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/greetd/greetd.spec"; then
    BUILD_GREETD=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/gtk4-layer-shell/gtk4-layer-shell.spec"; then
    BUILD_GTK4_LAYER_SHELL=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/cava/cava.spec"; then
    BUILD_CAVA=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/alacritty/alacritty.spec"; then
    BUILD_ALACRITTY=true
fi

if echo "$CHANGED_FILES" | grep -q "distro/fedora/xwayland-satellite/xwayland-satellite.spec"; then
    BUILD_XWAYLAND_SATELLITE=true
fi

# If no git history, check for uncommitted changes
if [[ -z "$CHANGED_FILES" ]]; then
    echo "ℹ️  No git history found, checking for uncommitted changes..."
    UNCOMMITTED=$(git diff --name-only 2>/dev/null || echo "")

    echo "$UNCOMMITTED" | grep -q "distro/fedora/quickshell/quickshell.spec" && BUILD_QUICKSHELL=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/quickshell/quickshell-git.spec" && BUILD_QUICKSHELL_GIT=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-qt-runtime/dux-qt-runtime.spec" && BUILD_DUX_QT_RUNTIME=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-qt-runtime/dux-qt-runtime-git.spec" && BUILD_DUX_QT_RUNTIME_GIT=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-qt-runtime/dux-qt-runtime-el10.spec" && BUILD_DUX_QT_RUNTIME_EL10=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-gop/dux-gop.spec" && BUILD_DUX_GOP=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/matugen/matugen.spec" && BUILD_MATUGEN=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/ghostty/ghostty.spec" && BUILD_GHOSTTY=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/fonts/material-symbols-fonts.spec" && BUILD_MATERIAL_SYMBOLS=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-search/dux-search.spec" && BUILD_DUX_SEARCH=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-calendar/dux-calendar.spec" && BUILD_DUX_CALENDAR=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-calendar/dux-calendar-git.spec" && BUILD_DUX_CALENDAR_GIT=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-files/dux-files.spec" && BUILD_DUX_FILES=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-files/dux-files-git.spec" && BUILD_DUX_FILES_GIT=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-edit/dux-edit.spec" && BUILD_DUX_EDIT=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-edit/dux-edit-git.spec" && BUILD_DUX_EDIT_GIT=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-music/dux-music.spec" && BUILD_DUX_MUSIC=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-music/dux-music-git.spec" && BUILD_DUX_MUSIC_GIT=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-greeter/dux-greeter.spec" && BUILD_DUX_GREETER=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-greeter/dux-greeter-git.spec" && BUILD_DUX_GREETER_GIT=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dux-icons/dux-icons.spec" && BUILD_DUX_ICONS=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dgop/dgop.spec" && BUILD_DGOP=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/danksearch/danksearch.spec" && BUILD_DANKSEARCH=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dankcalendar/dankcalendar.spec" && BUILD_DANKCALENDAR=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dankcalendar/dankcalendar-git.spec" && BUILD_DANKCALENDAR_GIT=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dms-greeter/dms-greeter.spec" && BUILD_DMS_GREETER=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/dms-greeter/dms-greeter-git.spec" && BUILD_DMS_GREETER_GIT=true

    # New CLI11 package
    echo "$UNCOMMITTED" | grep -q "distro/fedora/cli11/cli11.spec" && BUILD_CLI11=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/cpptrace/cpptrace.spec" && BUILD_CPPTRACE=true

    echo "$UNCOMMITTED" | grep -q "distro/fedora/qt6ct-kde/qt6ct-kde.spec" && BUILD_QT6CT_KDE=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/greetd/greetd.spec" && BUILD_GREETD=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/gtk4-layer-shell/gtk4-layer-shell.spec" && BUILD_GTK4_LAYER_SHELL=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/cava/cava.spec" && BUILD_CAVA=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/alacritty/alacritty.spec" && BUILD_ALACRITTY=true
    echo "$UNCOMMITTED" | grep -q "distro/fedora/xwayland-satellite/xwayland-satellite.spec" && BUILD_XWAYLAND_SATELLITE=true
fi

# Trigger builds
BUILDS_TRIGGERED=0

if [[ "$BUILD_QUICKSHELL" == true ]] || [[ "$FORCE_PACKAGE" == "quickshell" ]]; then
    trigger_build "quickshell" "distro/fedora/quickshell/quickshell.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_QUICKSHELL_GIT" == true ]] || [[ "$FORCE_PACKAGE" == "quickshell-git" ]]; then
    trigger_build "quickshell-git" "distro/fedora/quickshell/quickshell-git.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DUX_QT_RUNTIME" == true ]] || [[ "$FORCE_PACKAGE" == "dux-qt-runtime" ]]; then
    trigger_build "dux-qt-runtime" "distro/fedora/dux-qt-runtime/dux-qt-runtime.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DUX_QT_RUNTIME_GIT" == true ]] || [[ "$FORCE_PACKAGE" == "dux-qt-runtime-git" ]]; then
    trigger_build "dux-qt-runtime-git" "distro/fedora/dux-qt-runtime/dux-qt-runtime-git.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DUX_QT_RUNTIME_EL10" == true ]] || [[ "$FORCE_PACKAGE" == "dux-qt-runtime-el10" ]]; then
    trigger_build "dux-qt-runtime-el10" "distro/fedora/dux-qt-runtime/dux-qt-runtime-el10.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DUX_GOP" == true ]] || [[ "$FORCE_PACKAGE" == "dux-gop" ]]; then
    trigger_build "dux-gop" "distro/fedora/dux-gop/dux-gop.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DGOP" == true ]] || [[ "$FORCE_PACKAGE" == "dgop" ]]; then
    trigger_build "dgop" "distro/fedora/dgop/dgop.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_MATUGEN" == true ]] || [[ "$FORCE_PACKAGE" == "matugen" ]]; then
    trigger_build "matugen" "distro/fedora/matugen/matugen.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_GHOSTTY" == true ]] || [[ "$FORCE_PACKAGE" == "ghostty" ]]; then
    trigger_build "ghostty" "distro/fedora/ghostty/ghostty.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_MATERIAL_SYMBOLS" == true ]] || [[ "$FORCE_PACKAGE" == "material-symbols-fonts" ]]; then
    trigger_build "material-symbols-fonts" "distro/fedora/fonts/material-symbols-fonts.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DUX_SEARCH" == true ]] || [[ "$FORCE_PACKAGE" == "dux-search" ]]; then
    trigger_build "dux-search" "distro/fedora/dux-search/dux-search.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DUX_CALENDAR" == true ]] || [[ "$FORCE_PACKAGE" == "dux-calendar" ]]; then
    trigger_build "dux-calendar" "distro/fedora/dux-calendar/dux-calendar.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DUX_CALENDAR_GIT" == true ]] || [[ "$FORCE_PACKAGE" == "dux-calendar-git" ]]; then
    trigger_build "dux-calendar-git" "distro/fedora/dux-calendar/dux-calendar-git.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DANKSEARCH" == true ]] || [[ "$FORCE_PACKAGE" == "danksearch" ]]; then
    trigger_build "danksearch" "distro/fedora/danksearch/danksearch.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DANKCALENDAR" == true ]] || [[ "$FORCE_PACKAGE" == "dankcalendar" ]]; then
    trigger_build "dankcalendar" "distro/fedora/dankcalendar/dankcalendar.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DANKCALENDAR_GIT" == true ]] || [[ "$FORCE_PACKAGE" == "dankcalendar-git" ]]; then
    trigger_build "dankcalendar-git" "distro/fedora/dankcalendar/dankcalendar-git.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DUX_FILES" == true ]] || [[ "$FORCE_PACKAGE" == "dux-files" ]]; then
    trigger_build "dux-files" "distro/fedora/dux-files/dux-files.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DUX_FILES_GIT" == true ]] || [[ "$FORCE_PACKAGE" == "dux-files-git" ]]; then
    trigger_build "dux-files-git" "distro/fedora/dux-files/dux-files-git.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

# Source0 is the release tarball: skip, not fail, until upstream publishes v<Version> (no dux-edit release yet)
if [[ "$BUILD_DUX_EDIT" == true ]] || [[ "$FORCE_PACKAGE" == "dux-edit" ]]; then
    DUX_EDIT_VERSION=$(grep -oP '^Version:\s+\K[0-9.]+' distro/fedora/dux-edit/dux-edit.spec || echo "")
    if [[ -n "$DUX_EDIT_VERSION" ]] && curl -sfIL -o /dev/null \
        "https://github.com/duxlabs-dev/dux-edit/releases/download/v${DUX_EDIT_VERSION}/dedit-${DUX_EDIT_VERSION}.tar.gz"; then
        trigger_build "dux-edit" "distro/fedora/dux-edit/dux-edit.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
    else
        echo "⏭️  Skipping dux-edit: no upstream release tarball for v${DUX_EDIT_VERSION:-?} yet"
        BUILDS_SKIPPED=$((BUILDS_SKIPPED + 1))
    fi
fi

if [[ "$BUILD_DUX_EDIT_GIT" == true ]] || [[ "$FORCE_PACKAGE" == "dux-edit-git" ]]; then
    trigger_build "dux-edit-git" "distro/fedora/dux-edit/dux-edit-git.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

# Same, and releases up to 0.1.1 have the old app id: wait for a newer one
if [[ "$BUILD_DUX_MUSIC" == true ]] || [[ "$FORCE_PACKAGE" == "dux-music" ]]; then
    DUX_MUSIC_VERSION=$(grep -oP '^Version:\s+\K[0-9.]+' distro/fedora/dux-music/dux-music.spec || echo "")
    if [[ "$(printf '%s\n' "$DUX_MUSIC_VERSION" 0.1.1 | sort -V | tail -1)" != 0.1.1 ]] && curl -sfIL -o /dev/null \
        "https://github.com/duxlabs-dev/dux-music/releases/download/v${DUX_MUSIC_VERSION}/dux-music-${DUX_MUSIC_VERSION}.tar.gz"; then
        trigger_build "dux-music" "distro/fedora/dux-music/dux-music.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
    else
        echo "⏭️  Skipping dux-music: no upstream release tarball for v${DUX_MUSIC_VERSION:-?} newer than 0.1.1 yet"
        BUILDS_SKIPPED=$((BUILDS_SKIPPED + 1))
    fi
fi

if [[ "$BUILD_DUX_MUSIC_GIT" == true ]] || [[ "$FORCE_PACKAGE" == "dux-music-git" ]]; then
    trigger_build "dux-music-git" "distro/fedora/dux-music/dux-music-git.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DUX_GREETER" == true ]] || [[ "$FORCE_PACKAGE" == "dux-greeter" ]]; then
    trigger_build "dux-greeter" "distro/fedora/dux-greeter/dux-greeter.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DUX_GREETER_GIT" == true ]] || [[ "$FORCE_PACKAGE" == "dux-greeter-git" ]]; then
    trigger_build "dux-greeter-git" "distro/fedora/dux-greeter/dux-greeter-git.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DUX_ICONS" == true ]] || [[ "$FORCE_PACKAGE" == "dux-icons" ]]; then
    trigger_build "dux-icons" "distro/fedora/dux-icons/dux-icons.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DMS_GREETER" == true ]] || [[ "$FORCE_PACKAGE" == "dms-greeter" ]]; then
    trigger_build "dms-greeter" "distro/fedora/dms-greeter/dms-greeter.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_DMS_GREETER_GIT" == true ]] || [[ "$FORCE_PACKAGE" == "dms-greeter-git" ]]; then
    trigger_build "dms-greeter-git" "distro/fedora/dms-greeter/dms-greeter-git.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_CLI11" == true ]] || [[ "$FORCE_PACKAGE" == "cli11" ]]; then
    trigger_build "cli11" "distro/fedora/cli11/cli11.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_CPPTRACE" == true ]] || [[ "$FORCE_PACKAGE" == "cpptrace" ]]; then
    trigger_build "cpptrace" "distro/fedora/cpptrace/cpptrace.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_QT6CT_KDE" == true ]] || [[ "$FORCE_PACKAGE" == "qt6ct-kde" ]]; then
    trigger_build "qt6ct-kde" "distro/fedora/qt6ct-kde/qt6ct-kde.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_GREETD" == true ]] || [[ "$FORCE_PACKAGE" == "greetd" ]]; then
    trigger_build "greetd" "distro/fedora/greetd/greetd.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_GTK4_LAYER_SHELL" == true ]] || [[ "$FORCE_PACKAGE" == "gtk4-layer-shell" ]]; then
    trigger_build "gtk4-layer-shell" "distro/fedora/gtk4-layer-shell/gtk4-layer-shell.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_CAVA" == true ]] || [[ "$FORCE_PACKAGE" == "cava" ]]; then
    trigger_build "cava" "distro/fedora/cava/cava.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_ALACRITTY" == true ]] || [[ "$FORCE_PACKAGE" == "alacritty" ]]; then
    trigger_build "alacritty" "distro/fedora/alacritty/alacritty.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

if [[ "$BUILD_XWAYLAND_SATELLITE" == true ]] || [[ "$FORCE_PACKAGE" == "xwayland-satellite" ]]; then
    trigger_build "xwayland-satellite" "distro/fedora/xwayland-satellite/xwayland-satellite.spec" && BUILDS_TRIGGERED=$((BUILDS_TRIGGERED + 1))
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
if [[ $BUILDS_TRIGGERED -gt 0 ]]; then
    echo "✅ Triggered $BUILDS_TRIGGERED COPR build(s)"
    echo "📊 View builds: https://copr.fedorainfracloud.org/coprs/$COPR_OWNER/$COPR_PROJECT/builds/"
else
    echo "ℹ️  No builds triggered (no package changes detected)"
fi

# Fail if builds were expected but none triggered, so copr-cli, SCM or auth errors do not exit green
# A leg whose only spec changes belong to the other owner has nothing to build
if [[ $BUILDS_TRIGGERED -eq 0 ]] && { [[ $BUILDS_ATTEMPTED -gt 0 ]] || [[ $BUILDS_SKIPPED -eq 0 ]]; } \
    && { [[ -n "$CHANGED_FILES" ]] || [[ -n "${FORCE_PACKAGE:-}" ]]; }; then
    echo ""
    echo "❌ Builds were expected (changed files or forced package detected) but none were triggered."
    echo "   Check copr-cli output above for errors, and verify COPR SCM configuration."
    exit 1
fi
