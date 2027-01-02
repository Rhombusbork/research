#!/usr/bin/env python3
"""식약처 허가사항 API(공공데이터포털 15095677).
  python3 식약처.py 키               인증키를 입력받아 시험하고 저장한다
  python3 식약처.py 받기 리리카 ...   제품명으로 찾아 data/api/에 저장한다
키는 저장소 밖 ~/.config/mfds/key 에만 둔다(이 저장소는 공개다)."""
import getpass, json, os, pathlib, re, sys, urllib.error, urllib.parse, urllib.request

URL = "https://apis.data.go.kr/1471000/DrugPrdtPrmsnInfoService08/getDrugPrdtPrmsnDtlInq08"
KEY = pathlib.Path.home() / ".config/mfds/key"
OUT = pathlib.Path(__file__).resolve().parent / "data/api"


def clean(k):
    k = re.sub(r"\s", "", k)
    return urllib.parse.unquote(k) if "%" in k else k  # Encoding 키와 Decoding 키를 모두 받는다


def call(key, **params):
    """(items, 오류 문구)를 돌려준다. 오류 문구에 키나 주소를 넣지 않는다."""
    q = urllib.parse.urlencode({"serviceKey": key, "type": "json", "pageNo": 1, **params})
    try:
        with urllib.request.urlopen(f"{URL}?{q}", timeout=60) as r:
            text = r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8", "replace") or f"HTTP {e.code}"
    except OSError as e:
        return None, f"연결 실패: {type(e).__name__}"
    try:
        d = json.loads(text)
        d = d.get("response", d)
        if d["header"]["resultCode"] != "00":
            return None, f'{d["header"]["resultCode"]} {d["header"].get("resultMsg")}'
        items = d["body"].get("items") or []
        if isinstance(items, dict):
            items = items.get("item") or []
        items = items if isinstance(items, list) else [items]
        return [x.get("item", x) for x in items], None
    except (ValueError, KeyError, TypeError, AttributeError):
        return None, text.replace(key, "<키>").replace(urllib.parse.quote(key, safe=""), "<키>")[:400]


def set_key():
    k = clean(getpass.getpass("인증키를 붙여넣고 Enter (화면에는 안 보입니다): "))
    if not k:
        sys.exit("입력된 것이 없습니다. 다시 실행하세요.")
    print(f"{len(k)}글자를 받았습니다. 시험하는 중...")
    items, err = call(k, numOfRows=1)
    if err:
        sys.exit(f"실패, 저장하지 않았습니다.\n{err}")
    KEY.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(KEY, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(k)
    os.chmod(KEY, 0o600)
    print("성공. 키를 저장했습니다.")


def fetch(names):
    if not KEY.exists():
        sys.exit("저장된 키가 없습니다. 먼저: python3 식약처.py 키")
    # 파일에 직접 붙여넣은 경우: # 줄은 안내문이라 건너뛴다
    key = clean("".join(l for l in KEY.read_text().splitlines() if not l.lstrip().startswith("#")))
    if not key:
        sys.exit("키 파일이 비어 있습니다. 식약처_키.txt에 붙여넣고 저장하세요.")
    OUT.mkdir(parents=True, exist_ok=True)
    for n in names:
        items, err = call(key, item_name=n, numOfRows=20)
        if err:
            print(f"{n}: 실패 {err}")
            continue
        for x in items:
            (OUT / f'{x["ITEM_SEQ"]}.json').write_text(json.dumps(x, ensure_ascii=False, indent=1))
            print(n, x["ITEM_SEQ"], x["ITEM_NAME"], x.get("ETC_OTC_CODE"),
                  "주의사항", len(x.get("NB_DOC_DATA") or ""), "글자")
        if not items:
            print(f"{n}: 결과 없음")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["키"]:
        set_key()
    elif len(a) > 1 and a[0] == "받기":
        fetch(a[1:])
    else:
        sys.exit(__doc__)
