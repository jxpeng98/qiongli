#!/usr/bin/env bash
# Run native tests without unrelated protected host processes in the Linux scan.
set -euo pipefail

if [[ ${1:-} == --test-binary ]]; then
  shift
  # Only the application library shares a process table across its test cases.
  # Keep integration tests and independent crates at their normal parallelism.
  case "$1" in
    */qiongli-[0-9a-f]*) export RUST_TEST_THREADS=1 ;;
  esac
  exec "$@"
fi

# Plugin lifecycle tests repeatedly verify complete CLI copies. Optimize
# only the digest dependency, keeping test assertions and overflow checks.
cargo_test=("$(command -v cargo)" --config 'profile.test.package.sha2.opt-level=3')
platform=$(uname -s)
if [[ $platform == Linux || $platform == Darwin ]]; then
  host_triple=$(rustc -vV | awk '/^host:/ {print $2}')
  runner_array=$(python3 -c 'import json,sys; print(json.dumps(["bash", sys.argv[1], "--test-binary"]))' \
    "$(realpath "${BASH_SOURCE[0]}")")
  runner_config="target.$host_triple.runner=$runner_array"
  if [[ $platform == Darwin ]]; then
    # Concurrent process launches can inherit a test's advisory lock until exec.
    # Reuse the application-only serialization without Linux namespace setup.
    exec "${cargo_test[@]}" --config "$runner_config" test --no-fail-fast "$@"
  fi
  # sudo may reset HOME and PATH even when asked to preserve the environment.
  # Pass only runner settings needed by Rust, tests and capacity receipts.
  runner_env=("HOME=$HOME" "PATH=$PATH")
  for name in USER LOGNAME LANG CI CARGO_HOME RUSTUP_HOME RUSTUP_TOOLCHAIN CARGO_TARGET_DIR \
      QIONGLI_CAPACITY_OUTPUT_DIR QIONGLI_CAPACITY_SOURCE_COMMIT QIONGLI_CAPACITY_RUN_ID; do
    if [[ -n ${!name:-} ]]; then
      runner_env+=("$name=${!name}")
    fi
  done
  # Mount proc inside a new PID/mount namespace. Restore the runner environment
  # only after dropping privileges, so root never searches the runner's PATH.
  exec sudo unshare --mount --pid --fork --kill-child \
    --propagation private bash -c '
      set -euo pipefail
      # Avoid stacked /proc mounts: the production guard rejects ambiguity.
      umount -l /proc
      mount -t proc -o nosuid,nodev,noexec proc /proc
      exec setpriv --reuid "$1" --regid "$2" --clear-groups env -i "${@:3}"
    ' native-ci "$(id -u)" "$(id -g)" "${runner_env[@]}" \
      "${cargo_test[@]}" --config "$runner_config" test --no-fail-fast "$@"
fi
exec "${cargo_test[@]}" test --no-fail-fast "$@"
