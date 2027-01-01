#!/bin/bash
# requirements.txt가 빈 환경에서도 그대로 깔리는지 시험한다(재현성 16번). 사용: bash 채점/설치시험.sh
set -e
D=$(cd "$(dirname "$0")/.." && pwd)
T=$(mktemp -d /tmp/krlabel_req.XXXX)
python3 -m venv "$T/venv"
"$T/venv/bin/pip" install -q --upgrade pip
"$T/venv/bin/pip" install -r "$D/requirements.txt" --extra-index-url https://download.pytorch.org/whl/cpu
"$T/venv/bin/python" -c "import torch, transformers, ahocorasick, lxml.etree, polars, matplotlib; print('import ok', torch.__version__, transformers.__version__)"
echo "설치 시험 통과: $T"
rm -rf "$T"
