"""Candidate papers for new lessons: Retraction Watch retractions in pharmacology/toxicology or genetics whose reasons
include an honest error (Error in …, Results Not Reproducible, Contamination). Misconduct-only and paper-mill-only are left out.
Usage: python3 -I candidates_rw.py <retraction_watch.csv> > candidates/retractions_honest_error.tsv
Source CSV: Crossref (https://gitlab.com/crossref/retraction-watch-data). Cite Retraction Watch when used."""
import csv, re, sys
E = re.compile(r"^(Error in|Results Not Reproducible|Contamination)")
w = csv.writer(sys.stdout, delimiter="\t")
w.writerow(["record_id", "group", "original_date", "journal", "title", "doi", "pmid", "honest_reasons", "other_reasons", "retraction_date", "retraction_pmid"])
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8", errors="ignore")):
    if r["RetractionNature"].strip() != "Retraction": continue
    g = "약리·독성" if re.search("Pharmacology|Toxicology", r["Subject"]) else ("유전" if "Genetics" in r["Subject"] else "")
    if not g: continue
    rs = [x.strip("+ ").strip() for x in r["Reason"].split(";") if x.strip("+ ").strip()]
    hon = [x for x in rs if E.match(x)]
    if not hon: continue
    oth = [x for x in rs if not E.match(x) and not x.startswith(("Investigation", "Notice", "Date of"))]
    w.writerow([r["Record ID"], g, r["OriginalPaperDate"].split()[0], r["Journal"], r["Title"], r["OriginalPaperDOI"],
                r["OriginalPaperPubMedID"], ";".join(hon), ";".join(oth), r["RetractionDate"].split()[0], r["RetractionPubMedID"]])
