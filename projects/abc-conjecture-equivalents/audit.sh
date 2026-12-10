#!/usr/bin/env bash
# 统一入口；原有CI命令保持兼容。
set -Eeuo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
exec python3 -u audit_pdf.py --audit-all
