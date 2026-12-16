"""S2 — 유전형 행을 가진 연구 85개의 서술문(descriptions)과 큐레이터 코멘트(comments)를 받는다.

두 번째 측정 축("큐레이터가 문헌의 단위·표기를 교정하는가")이 성립하는지 보려면
코멘트가 실제로 채워져 있는지부터 세야 한다. 증분 저장 — 한 연구씩 바로 쓴다.

사용:
    python3 fetch_study_text.py --rows <classified_rows.tsv> --out-dir <work/data>
"""
import argparse, csv, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pkdb


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", required=True)
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()

    with open(a.rows, encoding="utf-8") as fh:
        sids = sorted({r["study_sid"] for r in csv.DictReader(fh, delimiter="\t")})

    cnt_path = os.path.join(a.out_dir, "study_text_counts.tsv")
    txt_path = os.path.join(a.out_dir, "study_descriptions.tsv")
    done = set()
    if os.path.exists(cnt_path):
        with open(cnt_path, encoding="utf-8") as fh:
            done = {l.split("\t")[0] for l in fh.readlines()[1:]}

    new = not os.path.exists(cnt_path)
    with open(cnt_path, "a", encoding="utf-8", newline="") as cf, \
         open(txt_path, "a", encoding="utf-8", newline="") as tf:
        cw, tw = csv.writer(cf, delimiter="\t"), csv.writer(tf, delimiter="\t")
        if new:
            cw.writerow(["study_sid", "http_ok", "study_comments", "study_descriptions",
                         "groupset_comments", "groupset_descriptions",
                         "outputset_comments", "outputset_descriptions", "licence"])
            tw.writerow(["study_sid", "where", "pk", "text"])
        for sid in sids:
            if sid in done:
                continue
            s = pkdb.get(f"{pkdb.BASE}studies/{sid}/?format=json")
            if not s:
                cw.writerow([sid, 0, "", "", "", "", "", "", ""]); cf.flush()
                continue
            gs, os_ = s.get("groupset") or {}, s.get("outputset") or {}
            def n(d, k):
                return len((d.get(k) or []))
            cw.writerow([sid, 1, n(s, "comments"), n(s, "descriptions"),
                         n(gs, "comments"), n(gs, "descriptions"),
                         n(os_, "comments"), n(os_, "descriptions"), s.get("licence") or ""])
            cf.flush()
            for where, d in (("study", s), ("groupset", gs), ("outputset", os_)):
                for item in (d.get("descriptions") or []):
                    tw.writerow([sid, where, item.get("pk"),
                                 (item.get("text") or "").replace("\t", " ").replace("\n", " ")])
                for item in (d.get("comments") or []):
                    tw.writerow([sid, where + "_comment", item.get("pk"),
                                 json.dumps(item, ensure_ascii=False)[:2000].replace("\t", " ")])
            tf.flush()
            print(sid, file=sys.stderr, flush=True)


if __name__ == "__main__":
    main()
