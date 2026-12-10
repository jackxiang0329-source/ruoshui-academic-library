#!/usr/bin/env bash
# 分阶段运行；任何失败均保留，不能因后续成功而覆盖退出状态。
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1
mkdir -p build-diagnostics || exit 1
status=0
printf 'script\tstatus\n' > build-diagnostics/audit-status.tsv
for script in audit_snapshot.py audit.py audit_dependencies.py audit_nevanlinna.py audit_elliptic_local.py audit_elliptic_crosscheck.py; do
  echo "=== $script ==="
  python3 -u "$script" 2>&1 | tee "build-diagnostics/$script.log"
  rc=$?
  printf '%s\t%s\n' "$script" "$rc" >> build-diagnostics/audit-status.tsv
  if (( rc != 0 )); then status=1; fi
done
cat build-diagnostics/audit-status.tsv
exit "$status"
