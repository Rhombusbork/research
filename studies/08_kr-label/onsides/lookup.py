"""약 이름으로 OnSIDES 데이터베이스(v3.1.1)를 찾아본다. 처음 한 번은 CSV로 SQLite 파일을 만든다.
사용: bash 해보기.sh 조회 <약 영어 이름> [보여 줄 개수]"""
import csv
import os
import sqlite3
import sys

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R, DB = f"{D}/data/onsides/release", f"{D}/data/onsides/onsides.db"
TABLES = ("product_label", "vocab_meddra_adverse_effect", "vocab_rxnorm_ingredient", "vocab_rxnorm_product",
          "product_adverse_effect", "product_to_rxnorm", "vocab_rxnorm_ingredient_to_product")


def build():
    print("처음이라 데이터베이스 파일을 만든다 …", flush=True)
    tmp = f"{DB}.{os.getpid()}.tmp"
    c = sqlite3.connect(tmp)
    c.executescript(open(f"{R}/schema/sqlite.sql", encoding="utf-8").read())
    for t in TABLES:
        rd = csv.reader(open(f"{R}/csv/{t}.csv", encoding="utf-8"))
        h = next(rd)
        c.executemany(f"INSERT INTO {t}({','.join(h)}) VALUES({','.join('?' * len(h))})",
                      ([x or None for x in r] for r in rd))
    c.executescript("CREATE INDEX i1 ON product_adverse_effect(product_label_id);"
                    "CREATE INDEX i2 ON product_to_rxnorm(rxnorm_product_id);")
    c.commit()
    c.close()
    os.replace(tmp, DB)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    arg = sys.argv[1:]
    top = int(arg.pop()) if len(arg) > 1 and arg[-1].isdigit() else 20
    drug = " ".join(arg).lower()
    if not os.path.exists(DB):
        build()
    c = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    ing = c.execute("SELECT rxnorm_id, rxnorm_name FROM vocab_rxnorm_ingredient WHERE lower(rxnorm_name)=?", (drug,)).fetchall()
    if not ing:
        near = [x[0] for x in c.execute("SELECT rxnorm_name FROM vocab_rxnorm_ingredient WHERE lower(rxnorm_name) LIKE ? LIMIT 10", (f"%{drug}%",))]
        sys.exit(f"'{drug}' 성분이 없다. 비슷한 이름: {', '.join(near) or '없음'}")
    # 단일 성분 제품만 센다. 복합제 라벨에는 다른 성분의 이상반응이 섞인다.
    c.execute("CREATE TEMP TABLE l AS SELECT DISTINCT r.label_id FROM vocab_rxnorm_ingredient_to_product i "
              "JOIN product_to_rxnorm r ON r.rxnorm_product_id=i.product_id WHERE i.ingredient_id=? AND "
              "(SELECT count(DISTINCT ingredient_id) FROM vocab_rxnorm_ingredient_to_product WHERE product_id=i.product_id)=1", (ing[0][0],))
    src = dict(c.execute("SELECT source, count(*) FROM product_label JOIN l USING(label_id) GROUP BY 1"))
    total = sum(src.values())
    if not total:
        sys.exit(f"{ing[0][1]}: 이 성분만 든 제품 라벨이 없다.")
    print(f"{ing[0][1]} · 단일 성분 라벨 {total}개 ({', '.join(f'{k} {v}' for k, v in sorted(src.items()))})\n")
    print("라벨 수   비율  섹션      나라         이상반응 (MedDRA 용어)")
    for t, k, sec, s in c.execute(
            "SELECT m.meddra_name, count(DISTINCT a.product_label_id) k, group_concat(DISTINCT a.label_section), group_concat(DISTINCT p.source) "
            "FROM l JOIN product_adverse_effect a ON a.product_label_id=l.label_id JOIN product_label p ON p.label_id=l.label_id "
            "JOIN vocab_meddra_adverse_effect m ON m.meddra_id=a.effect_meddra_id GROUP BY m.meddra_id ORDER BY k DESC, 1 LIMIT ?", (top,)):
        print(f"{k:>7}{k / total:>7.0%}  {sec:<9} {s:<12} {t}")
    print("\n비율은 이 용어가 적힌 라벨의 비율이다. 환자에게 생기는 빈도가 아니다.")


main()
