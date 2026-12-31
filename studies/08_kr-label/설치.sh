#!/bin/bash
# 2번 항목 준비: 전용 venv(CPU), 압축 풀기. 사용: bash 설치.sh
set -x
D=$(cd "$(dirname "$0")" && pwd); cd "$D" || exit 1
python3 -m venv venv || exit 1
./venv/bin/pip install -q --upgrade pip
./venv/bin/pip install -q torch --index-url https://download.pytorch.org/whl/cpu || exit 1
./venv/bin/pip install -q transformers polars lxml matplotlib || exit 1
mkdir -p data/onsides/release
python3 -I -c "
import zipfile
z = zipfile.ZipFile('data/onsides/onsides-v3.1.1.zip')
z.extractall('data/onsides/release')
print([n for n in z.namelist()][:30])
"
for t in data/askfdalabel/askfdalabel-v2.tar.gz data/askfdalabel/askfdalabel-v5.tar.gz data/tac2017/gold_xml.tar.gz data/tac2017/train_xml.tar.gz; do
  tar xzf "$t" -C "$(dirname "$t")" || exit 1
done
./venv/bin/python -c "import torch, transformers; print('torch', torch.__version__, 'transformers', transformers.__version__)"
