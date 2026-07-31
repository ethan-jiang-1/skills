#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: bash migrate-project-skills.sh [--dry-run|--apply]

Run this from the root of one project. --dry-run is the default.
EOF
}

case "${1:---dry-run}" in
  --dry-run)
    APPLY=0
    ;;
  --apply)
    APPLY=1
    ;;
  --help|-h)
    usage
    exit 0
    ;;
  *)
    usage >&2
    exit 2
    ;;
esac

GLOBAL_SKILLS="${HOME}/.agents/skills"
ANCHOR="${GLOBAL_SKILLS}/ask-matt"

if [[ ! -d "$ANCHOR" ]]; then
  printf 'Cannot find the global ask-matt skill at %s.\n' "$ANCHOR" >&2
  printf 'Refresh the global symlink layer before migrating projects.\n' >&2
  exit 1
fi

# Resolve the repository through a global skill without relying on GNU readlink.
anchor_dir="$(cd "$ANCHOR" && pwd -P)"
SKILL_REPO="$(cd "$anchor_dir/../../.." && pwd -P)"

if [[ ! -e "$SKILL_REPO/.git" || ! -d "$SKILL_REPO/skills" ]]; then
  printf 'The global anchor does not resolve to a checkout of this skills repo: %s\n' \
    "$SKILL_REPO" >&2
  exit 1
fi

if [[ "$(git -C "$SKILL_REPO" rev-parse --is-shallow-repository)" == "true" ]]; then
  printf 'The skills checkout has shallow history and cannot identify all legacy names.\n' >&2
  printf 'Fetch the full history before migrating projects.\n' >&2
  exit 1
fi

current_names() {
  find "$SKILL_REPO/skills" \
    -type f \
    -name SKILL.md \
    ! -path '*/deprecated/*' \
    -exec dirname {} \; |
    while IFS= read -r skill_dir; do
      basename "$skill_dir"
    done |
    sort -u
}

historical_names() {
  git -C "$SKILL_REPO" log --all --format= --name-only -- skills |
    while IFS= read -r skill_path; do
      case "$skill_path" in
        skills/*/SKILL.md)
          basename "$(dirname "$skill_path")"
          ;;
      esac
    done |
    sort -u
}

CURRENT_NAMES="$(current_names)"
LEGACY_NAMES="$(comm -23 <(historical_names) <(current_names))"

if [[ -z "$CURRENT_NAMES" ]]; then
  printf 'No current skills were found in %s.\n' "$SKILL_REPO" >&2
  exit 1
fi

missing_global=0
while IFS= read -r name; do
  if [[ ! -d "$GLOBAL_SKILLS/$name" ]]; then
    printf 'Global skill is missing: %s\n' "$GLOBAL_SKILLS/$name" >&2
    missing_global=1
    continue
  fi

  resolved_global="$(cd "$GLOBAL_SKILLS/$name" && pwd -P)"
  case "$resolved_global" in
    "$SKILL_REPO"/skills/*)
      ;;
    *)
      printf 'Global skill does not resolve into this checkout: %s -> %s\n' \
        "$GLOBAL_SKILLS/$name" "$resolved_global" >&2
      missing_global=1
      ;;
  esac
  fi
done <<< "$CURRENT_NAMES"

if [[ "$missing_global" -ne 0 ]]; then
  printf 'Refresh the global symlink layer before migrating projects.\n' >&2
  exit 1
fi

TARGET_DIRS=()
for dir in .claude/skills .agents/skills .codex/skills; do
  if [[ -L "$dir" ]]; then
    printf 'Skip %s: the whole directory is already a symlink.\n' "$dir"
  elif [[ -d "$dir" ]]; then
    TARGET_DIRS+=("$dir")
  elif [[ -e "$dir" ]]; then
    printf 'Skip %s: it exists but is not a directory.\n' "$dir" >&2
  fi
done

if [[ "${#TARGET_DIRS[@]}" -eq 0 ]]; then
  printf 'No project-local skill directory exists; global skills already apply. Nothing to migrate.\n'
  exit 0
fi

action_count=0

for dir in "${TARGET_DIRS[@]}"; do
  while IFS= read -r name; do
    target="$dir/$name"
    if [[ -e "$target" || -L "$target" ]]; then
      printf '%s %s -> %s\n' \
        "replace" "$target" "$GLOBAL_SKILLS/$name"
    else
      printf '%s %s -> %s\n' \
        "link" "$target" "$GLOBAL_SKILLS/$name"
    fi
    action_count=$((action_count + 1))

    if [[ "$APPLY" -eq 1 ]]; then
      if [[ -e "$target" || -L "$target" ]]; then
        rm -rf -- "$target"
      fi
      ln -s "$GLOBAL_SKILLS/$name" "$target"
    fi
  done <<< "$CURRENT_NAMES"

  while IFS= read -r name; do
    [[ -n "$name" ]] || continue
    target="$dir/$name"
    if [[ -e "$target" || -L "$target" ]]; then
      printf '%s %s\n' "remove obsolete" "$target"
      action_count=$((action_count + 1))

      if [[ "$APPLY" -eq 1 ]]; then
        rm -rf -- "$target"
      fi
    fi
  done <<< "$LEGACY_NAMES"
done

if [[ "$APPLY" -eq 0 ]]; then
  printf '\nDry run: %s changes would be made. Re-run with --apply to make them.\n' \
    "$action_count"
else
  printf '\nMigrated %s entries to the global skill layer.\n' "$action_count"
fi
