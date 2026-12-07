#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SKILLS_SRC="${REPO_ROOT}/skills"

CORE_SKILLS=(poteto be-delusional sharpen reframe)
OPTIONAL_SKILLS=(explain-this)
DEFAULT_TARGETS=(
  "${HOME}/.gemini/config/skills"
  "${HOME}/.agents/skills"
  "${HOME}/.claude/skills"
  "${HOME}/.codex/skills"
)

ACTION="install"
DRY_RUN=0
WITH_EXPLAIN_THIS=0
HAD_CONFLICT=0
CUSTOM_TARGETS=()

usage() {
  cat <<EOF
Usage: $(basename "$0") [--install | --uninstall | --status] [--with-explain-this | --all] [--dry-run] [--target DIR ...]

Core skills (installed by default): ${CORE_SKILLS[*]}
Optional skills (opt-in via --with-explain-this or --all): ${OPTIONAL_SKILLS[*]}

Default targets:
  ~/.gemini/config/skills
  ~/.agents/skills
  ~/.claude/skills
  ~/.codex/skills
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --install) ACTION="install"; shift ;;
    --uninstall) ACTION="uninstall"; shift ;;
    --status) ACTION="status"; shift ;;
    --with-explain-this|--all) WITH_EXPLAIN_THIS=1; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    --target)
      [[ $# -ge 2 ]] || { echo "Missing value for --target" >&2; exit 2; }
      CUSTOM_TARGETS+=("$2")
      shift 2
      ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
done

SKILLS=("${CORE_SKILLS[@]}")
if [[ ${WITH_EXPLAIN_THIS} -eq 1 || "${ACTION}" == "status" ]]; then
  SKILLS+=("${OPTIONAL_SKILLS[@]}")
fi

if [[ ${#CUSTOM_TARGETS[@]} -gt 0 ]]; then
  TARGETS=("${CUSTOM_TARGETS[@]}")
else
  TARGETS=("${DEFAULT_TARGETS[@]}")
fi

is_optional() {
  local name="$1"
  for opt in "${OPTIONAL_SKILLS[@]}"; do
    [[ "${opt}" == "${name}" ]] && return 0
  done
  return 1
}

run_cmd() {
  if [[ ${DRY_RUN} -eq 1 ]]; then
    echo "[dry-run] $*"
  else
    "$@"
  fi
}

for target in "${TARGETS[@]}"; do
  for skill in "${SKILLS[@]}"; do
    src="${SKILLS_SRC}/${skill}"
    dst="${target}/${skill}"

    if [[ ! -d "${src}" ]]; then
      echo "[error] missing source skill: ${src}" >&2
      exit 1
    fi

    case "${ACTION}" in
      install)
        if [[ ! -d "${target}" ]]; then
          run_cmd mkdir -p "${target}"
        fi
        if [[ -L "${dst}" ]]; then
          current="$(readlink "${dst}")"
          if [[ "${current}" == "${src}" ]]; then
            echo "[ok]      ${dst} -> ${src}"
          else
            run_cmd ln -sfn "${src}" "${dst}"
            echo "[updated] ${dst} -> ${src} (was ${current})"
          fi
        elif [[ -e "${dst}" ]]; then
          echo "[skip]    ${dst} exists and is not a symlink; remove manually first" >&2
          HAD_CONFLICT=1
          continue
        else
          run_cmd ln -s "${src}" "${dst}"
          echo "[linked]  ${dst} -> ${src}"
        fi
        ;;
      uninstall)
        if [[ -L "${dst}" ]]; then
          current="$(readlink "${dst}")"
          if [[ "${current}" == "${src}" ]]; then
            run_cmd rm "${dst}"
            echo "[removed] ${dst}"
          else
            echo "[skip]    ${dst} points elsewhere (${current})"
          fi
        elif [[ -e "${dst}" ]]; then
          echo "[skip]    ${dst} is not a symlink"
        else
          echo "[absent]  ${dst}"
        fi
        ;;
      status)
        tag=""
        if is_optional "${skill}"; then
          tag=" (optional)"
        fi
        if [[ -L "${dst}" ]]; then
          echo "[linked]  ${dst} -> $(readlink "${dst}")${tag}"
        elif [[ -e "${dst}" ]]; then
          echo "[real]    ${dst} (not a symlink)${tag}"
        else
          echo "[missing] ${dst}${tag}"
        fi
        ;;
    esac
  done
done

if [[ ${HAD_CONFLICT} -ne 0 ]]; then
  echo "[warn]    Completed with conflicts above; resolve skipped non-symlink paths manually." >&2
  exit 1
fi
