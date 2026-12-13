# Source ladder

HTTP status codes checked directly in this environment on 2026-12-10 ("Check" column). No need to re-check before lookups, but fix this table when something fails.

## MCP connectors first (added 2026-12-11)

Before hitting REST directly, see whether a connector exists. List: [connections.md](../../../connections.md). (All MCP servers are off by default since 2026-12-13 — enable via `/mcp` when needed.)

| Connector | Use for | Advantage over REST |
|---|---|---|
| `pubmed` | literature search, **full text** (`get_full_text_article`), citation tracking | can bypass the PMC captcha block seen on 2026-12-10 |
| `consensus` | whether prior work exists, evidence synthesis (400M+ papers) | broad in one go — but results are secondary summaries; confirm in the original |
| `clinical-trials` | trial design, endpoints, sponsors | shorter queries than REST v2 |
| `chembl` | compounds, targets, IC50/Ki | — |
| `opentargets` | target–disease association evidence | no hand-written GraphQL |
| `biorxiv` | preprints | no keyword search (date/category only) |
| `wiley-scholar` | Wiley journal full text | one way around paywalls |
| `web-fetch` agent | general page body | this session has no WebFetch tool |

**Caution.** Connector results can't be reproduced by script. Record the tool name and arguments verbatim in the evidence ledger.
Summary-type results like `consensus` are never evidence themselves; go down to the original paper.

## Primary sources by proposition type

| Proposition | Look first at |
|---|---|
| Drug–gene clinical recommendations | CPIC API, DPWG (literature), FDA label (openFDA label) |
| Variant–phenotype association | GWAS Catalog v2, ClinVar, gnomAD (frequency) |
| Clinical results, trial design | ClinicalTrials.gov v2, peer-reviewed papers |
| Adverse-event signals | openFDA FAERS (reporting bias must be stated) |
| PK parameters, models | PK-DB, literature |
| Whether prior work exists | cross Europe PMC + OpenAlex + PubMed. Never write "없다" from one alone |
| Tool/code existence | GitHub API (stars, last commit, license), PyPI JSON |

## Confirmed endpoints

| Source | Endpoint | Check |
|---|---|---|
| Europe PMC | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=…&format=json` | 200 |
| PubMed E-utilities | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=…&retmode=json` | 200 |
| ClinVar | same E-utilities, `db=clinvar` | 200 |
| ClinicalTrials.gov | `https://clinicaltrials.gov/api/v2/studies?query.term=…` | 200 |
| openFDA FAERS | `https://api.fda.gov/drug/event.json?search=…&limit=…` | 200 |
| openFDA label | `https://api.fda.gov/drug/label.json?search=openfda.generic_name:…` | 200 |
| CPIC | `https://api.cpicpgx.org/v1/gene?symbol=eq.…` (PostgREST syntax) | 200 |
| GWAS Catalog | `https://www.ebi.ac.uk/gwas/api/v2/studies?size=…` | 200 |
| PK-DB | `https://pk-db.com/api/v1/studies/?format=json` | 200 |
| OpenAlex | `https://api.openalex.org/works?search=…` | 200 |
| Crossref | `https://api.crossref.org/works?query=…` | 200 |
| DailyMed | `https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json?drug_name=…` | 200 |
| gnomAD | `https://gnomad.broadinstitute.org/api` (GraphQL POST) | 200 |
| Open Targets | `https://api.platform.opentargets.org/api/v4/graphql` (GraphQL POST; GET gives 400) | 400/reachable |

## Didn't work

| Source | Status | Instead |
|---|---|---|
| PharmGKB API `api.pharmgkb.org/v1/...` | 000 (no response here, 2026-12-10) | CPIC API + PharmGKB download files or browser |
| GWAS Catalog `rest/api`, `summary-statistics/api` | 410 Gone | v2 API |
| Semantic Scholar | 429 (rate-limited without key) | OpenAlex, Crossref |

## Material already in the repo
Check earlier research rounds in `resources/` first. Before searching the same question again, `grep -ri`.

## Rules
- Record query, DB, date and hit count in the evidence ledger. Irreproducible lookups are not evidence.
- Never commit API keys or tokens (CLAUDE.md / docs/commits.md).
- For FAERS and other report-based data, state "no denominator" and reporting bias in the verdict.
