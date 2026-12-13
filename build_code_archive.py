#!/usr/bin/env python3
"""Build one Markdown archive of every analysis script written for the gene-related studies.

Each entry: a one-line English memo of what the code does, then the full source.
Excluded: resources/pkdb-dump/** (third-party codebase dump, not our code),
resources/browser/br.py (tooling), pharmacometrics_1h/sim.py (archived teaching material).
Duplicates across worktrees and _hub symlinks are collapsed by content hash.

Usage:
    python3 build_code_archive.py --out research-code-archive.md
"""
import argparse, hashlib, os, glob

ROOT = "/home/neojun6007/research"
WT = ROOT + "/.worktrees"

# (study section title, [(path, English memo), ...])
SECTIONS = [
("IEI structure-based variant interpretation (study/iei-structure-variant)", [
 ("iei/parse_iuis_pdf.py", "Parse the IUIS 2024 classification PDF text into a gene CSV, anchoring rows on 6-digit OMIM ids."),
 ("iei/parse_iuis_xml.py", "Re-parse the same classification from the paper's Europe PMC table XML, so rows without an OMIM id are no longer missed."),
 ("iei/audit_gene_mapping.py", "Resolve IUIS gene symbols to current HGNC symbols and UniProt accessions, and audit the cached accessions."),
 ("iei/collect_iei.py", "First-pass collection of the IEI gene list and per-gene metadata."),
 ("iei/fetch_clinvar_missense.py", "Pull per-gene missense variants and clinical significance from ClinVar."),
 ("iei/fetch_structures.py", "Download AlphaFold monomer models for the IEI genes; resumable and parallel."),
 ("iei/fetch_rag_complexes.py", "Download the mouse RAG complex structures and the UniProt sequences used to align them."),
 ("iei/map_complex_contacts.py", "Compute per-residue partner and DNA contacts in the mouse RAG complexes and transfer them to human numbering."),
 ("iei/map_variants_structure.py", "Map ClinVar missense variants onto AlphaFold monomers and attach structural features (RSA, pLDDT, DSSP, site distance)."),
 ("iei/differentiation_feasibility.py", "Count, from public data, how feasible each of three candidate research angles is."),
 ("iei/gap_search_apis.py", "Prior-art sweep over Europe PMC full text and preprints plus Semantic Scholar citation following."),
 ("iei/fetch_prior_fulltext.py", "Fetch prior-art full texts through public APIs (Europe PMC XML, bioRxiv PDF) because page fetching is blocked."),
 ("iei/s0_mechanism_labels.py", "Decide, against pre-set thresholds, whether GLOF can supply GOF/LOF labels for IEI pathogenic missense variants."),
 ("iei/s1_clinvar_panel.py", "Build the ClinVar panel for the IEI genes from the bulk file, with WT checks and per-transcript numbering offsets."),
 ("iei/s2_select_complexes.py", "Select the experimental structures for each IEI protein under the pre-fixed resolution and partner rules."),
 ("iei/s3_residue_interfaces.py", "Compute per-residue interfaces in assembly 1 of each selected structure and transfer them to UniProt numbering via SIFTS."),
 ("iei/s4_monomer_rsa.py", "Compute per-residue RSA and pLDDT from the AlphaFold monomers, dropping genes whose model disagrees with the canonical sequence."),
 ("iei/s5_primary_test.py", "Run the primary test H1 once: stratified common odds ratio for interface enrichment, plus controls and the confirmatory model."),
 ("iei/s6_sensitivity.py", "Run the six pre-specified sensitivities and the exploratory GOF/LOF and IUIS-category analyses."),
 ("iei/s7_review_checks.py", "Post-hoc review checks: annotation density, exposure balance, single-entry dependence, contribution skew, coverage stratification, exposure interaction."),
 ("iei/s8_experimental_rsa.py", "Compute RSA from the experimental structures with partner chains removed, to test whether the monomer-RSA stratification drove the result."),
]),
("CPIC answer-key drift (study/cpic-answer-key-drift)", [
 ("cpicd/cpic_snapshot_probe.py", "Probe whether past snapshots of the CPIC function-assignment tables can be retrieved."),
 ("cpicd/cpic_snapshot_scope.py", "Establish how far back, and at which layers, past versions of the answer key survive."),
 ("cpicd/cpic_file_history.py", "Check whether CPIC kept the function-assignment tables as per-version files."),
 ("cpicd/cpic_revision_history.py", "Check whether CPIC left a machine-readable record of reversing its own function assignments."),
 ("cpicd/cpic_version_diff.py", "Reconstruct the reversal history by diffing successive versions of the function-assignment tables."),
 ("cpicd/cpic_phenotype_drift_pilot.py", "Pilot: count how many genotypes change phenotype when the answer-key version changes."),
 ("cpicd/phenotype_all_releases.py", "Extend the phenotype layer to every release and get the distribution over time."),
 ("cpicd/cpic_drift_frequency_weight.py", "Weight answer-key changes by population allele frequency."),
 ("cpicd/cpic_drift_timeline.py", "Test whether the drift is continuous or concentrated in a few revisions."),
 ("cpicd/cpic_recommendation_drift.py", "Decision gate: test whether answer-key drift propagates all the way to dosing recommendations."),
 ("cpicd/cpic_rec_changelog_dates.py", "Attach dates to CPIC recommendation changes."),
 ("cpicd/rec_change_dates.py", "Find which release each recommendation change happened in."),
 ("cpicd/rec_change_dates_interim.py", "Read the interim state of the all-drug release sweep."),
 ("cpicd/cpic_multigene_drift.py", "Add multi-gene drugs to the denominator, the last gap in the drift synthesis."),
 ("cpicd/combine_denominator.py", "Merge the single-gene and multi-gene syntheses into one denominator."),
 ("cpicd/patient_level_impact.py", "Convert answer-key drift into a share of patients."),
 ("cpicd/release_patient_weight.py", "Falsification check: how many patients each grade-changing release reaches."),
 ("cpicd/individual_level_validation.py", "Redo the combination and frequency weighting per person instead of per genotype."),
 ("cpicd/guideline_provenance.py", "Decide whether a given recommendation change was a guideline revision or an erratum."),
 ("cpicd/cpic_indication_divergence.py", "Measure whether CPIC recommendations diverge by indication for the same genotype and drug."),
 ("cpicd/cpic_vs_journal.py", "Widen the claim that CPIC updates lead the journals from one event to the full set."),
 ("cpicd/label_pgx_history.py", "Test whether US label pharmacogenomic wording changes can be dated by diffing label versions."),
 ("cpicd/evidence_query.py", "Keep the evidence lookups in a file, as the reproducibility rule requires."),
 ("cpicd/verify_closure.py", "Closure check: confirm every number in the documents comes from an output file and no stale number survives."),
]),
("CYP2D6 activity-system validation (study/cyp2d6-activity-system)", [
 ("cyp/fetch_cpic.py", "Fetch CYP2D6 allele activity values and the diplotype translation table from the CPIC API."),
 ("cyp/fetch_cpic_frequencies.py", "Fetch per-population CYP2D6 allele frequencies from the CPIC API."),
 ("cyp/pkdb.py", "Shared PK-DB client used by all three topics."),
 ("cyp/fetch_datafile_index.py", "Retrieve and store the full PK-DB datafile index."),
 ("cyp/fetch_pkdb_datafiles.py", "Bulk-collect the PK-DB curation source files for the 13 eligible studies."),
 ("cyp/probe_data_api.py", "Test anonymously the /data/* paths found in the PK-DB source."),
 ("cyp/probe_live_endpoints.py", "Sweep the live PK-DB REST endpoints anonymously."),
 ("cyp/probe_outputs.py", "Re-check anonymous access to PK-DB observations (outputs/subsets)."),
 ("cyp/scan_licence.py", "Count the licence distribution across 803 PK-DB studies."),
 ("cyp/genotype_inventory.py", "Aggregate the PK-DB genotype inventory and re-count CYP2D6 analysis units per substrate."),
 ("cyp/check_gaedigk_provenance.py", "Verify the data provenance of the PK-DB 'Gaedigk2013' entry."),
 ("cyp/check_group_nesting.py", "Check exhaustively whether PK-DB groups nest inside one another."),
 ("cyp/build_tables.py", "Join the CEPAM APA table and the CPIC activity table on the allele key."),
 ("cyp/s3_lib.py", "Shared S3 code: load inputs, parse diplotypes, score both activity systems."),
 ("cyp/s3_assign.py", "S3: apply CPIC activity scores and CEPAM APA to PK-DB diplotypes and count reclassifications."),
 ("cyp/s3_verify.py", "S3 independent check: recount from the output TSVs and raw data without reusing the aggregation logic."),
 ("cyp/s3_uncertainty.py", "S3 post-hoc: propagate CEPAM's own confidence intervals through diplotypes to see if reclassification survives them."),
 ("cyp/s4_dorado_input.py", "S4 input: reconcile three digitisations of Dorado 2017 against the paper's Table 2."),
 ("cyp/s4_eligibility.py", "S4 eligibility: from the PK-DB source files, judge per study whether genotype and measurement can be linked."),
 ("cyp/s4_exposure.py", "S4: compare both activity systems against measured exposure (urinary metabolic ratio)."),
 ("cyp/s5_population.py", "S5: estimate per-population phenotype reclassification rates from allele frequencies."),
 ("cyp/s7_activity_matrix.py", "S7: collect CYP2D6 allele activity values by substrate and report the spread."),
 ("cyp/fetch_prior_art_activity_systems.py", "S7 input: collect every prior system that back-calculated CYP2D6 activity from measured exposure."),
 ("cyp/circularity_check.py", "Re-examine the study's no-circularity claim from the side of the system being judged."),
 ("cyp/circularity_pmid_exact.py", "Cross-audit follow-up: take the 13 PK-DB PMIDs from PK-DB metadata and re-measure the overlap with the CPIC evidence."),
 ("cyp/cyp2d6_findings_audit.py", "Count what the CPIC activity values under test were actually assigned from."),
]),
("Other-gene survey for the activity-system question", [
 ("ogs/cpic_gene_survey.py", "Count, per gene, what translation systems CPIC has, via its API."),
 ("ogs/mavedb_pgx_survey.py", "Count, per pharmacogene, the continuous measurements available in MaveDB."),
 ("ogs/pkdb_gene_substrates.py", "Per gene, extract the substrates and measurement counts of PK-DB studies carrying genotypes."),
 ("ogs/cluster_substrates.py", "Count, per gene, how many studies cluster on the same substrate."),
]),
("Debates and gating analyses (studies/00_debates)", [
 ("dbt/cpic_gate.py", "Count how many CPIC alleles pair one-to-one with a deep mutational scanning score."),
 ("dbt/cpic_evidence_audit.py", "Attack the riskiest assumption: whether CPIC function grades are independent of DMS data."),
 ("dbt/cpic_findings_dump.py", "Dump the full CPIC `findings` text for the gating set of alleles."),
 ("dbt/gate_overlap.py", "Measure the overlap between the two gating sets."),
 ("dbt/g6pd_dms_overlap.py", "Count the variants where Geck 2026's G6PD multiplexed assay pairs one-to-one with CPIC G6PD function grades."),
 ("dbt/g6pd_class_separation.py", "Test whether the multiplexed assay separates the CPIC G6PD grade structure."),
 ("dbt/g6pd_class_figure.py", "Plot the multiplexed score distribution by CPIC G6PD grade across activity, expression and binding."),
 ("dbt/g6pd_who_class.py", "Check whether CPIC's G6PD grades are tied to the 1985 WHO classes and whether that split tracks phenotype."),
 ("dbt/pharmvar_vs_cpic.py", "Check whether the PharmVar assignments Hajto 2026 used as ground truth match the CPIC function grades."),
 ("dbt/apf2_set1_genes.py", "Extract the gene set from the supplementary data of APF2 (Pharmacogenomics J 2024)."),
 ("dbt/patch_verdict.py", "Apply reviewer-driven patches to a verdict document, requiring each original string to appear exactly once."),
]),
("AI x genomics literature patterns (study/ai-genomics-patterns)", [
 ("aig/corpus.py", "Download the whole AI-x-genomics paper population from Europe PMC."),
 ("aig/sample.py", "Remove preprint/published duplicates and draw a random sample from the population."),
 ("aig/signals.py", "Count title and abstract signal-word rates by year across the deduplicated population."),
 ("aig/slice.py", "Cut the cross-discipline slices from the population (pharmacogenomics, pharmacokinetics, causal inference)."),
 ("aig/analyze.py", "Aggregate the hand-coded sample: distributions, cross-tabs, frequent combinations, Wilson intervals."),
 ("aig/exemplars.py", "Confirm the exemplar paper of each type in Europe PMC (existence, DOI, journal, citations)."),
]),
("AI genomics tool evaluation (resources/ai-genomics-tools)", [
 ("agt/citers.py", "Collect, from OpenAlex, the papers citing a set of seed papers."),
 ("agt/evidence.py", "Measure a tool's real-world use from publication data."),
 ("agt/context.py", "Extract the sentences mentioning a tool name from open-access PMC full texts."),
 ("agt/sample.py", "Draw the sample used for reading off usage type."),
 ("agt/tables.py", "Extract tables, captions and model-name sentences from arXiv HTML and PMC XML."),
 ("agt/mr_quality.py", "Measure the share of papers using a tool that also carry corroborating evidence."),
 ("agt/opinions.py", "Collect practitioner opinions through official public APIs."),
]),
("Literature sweeps and candidate generation (resources/lit-sweep, pgx-starallele)", [
 ("lsw/sweep.py", "Sweep recent preprints broadly and filter to what is reproducible here."),
 ("lsw/epmc.py", "Collect candidate papers through Europe PMC full-text search."),
 ("lsw/epmc2.py", "Second pass: group topics by title and abstract and find open-code signals in full text, ordered by date."),
 ("lsw/pkdb_count.py", "Count genotype and phenotype rows among PK-DB flat group rows, saving incrementally."),
 ("lsw/gen.py", "Generate candidate combinations mechanically and apply the automatic first-round exclusions."),
 ("lsw/gen2.py", "Second pass: keep only combinations whose data flow actually connects."),
 ("psa/genes.py", "Measure the literature landscape of each candidate gene through Europe PMC."),
 ("psa/benchmarks.py", "Count the independent benchmarks that already exist."),
 ("psa/gaps.py", "Count how occupied each candidate direction already is, before choosing one."),
 ("psa/abstracts.py", "Fetch the full abstracts of named papers from Europe PMC rather than judging from titles."),
]),
]

PREFIX = {
 "iei": [WT+"/iei-structure-variant/iei-structure-variant/scripts"],
 "cpicd": [WT+"/cpic-answer-key-drift/studies/01_answer-key-drift/work/scripts",
           WT+"/cpic-answer-key-drift/studies/00_debates/work/scripts",
           ROOT+"/studies/00_debates/work/scripts"],
 "cyp": [WT+"/cyp2d6-activity-system/studies/02_cyp2d6_activity_system/work/scripts",
         ROOT+"/studies/02_cyp2d6_activity_system/work/scripts"],
 "ogs": [WT+"/cyp2d6-activity-system/cyp2d6-activity-system/other-gene-survey/scripts",
         ROOT+"/cyp2d6_활성체계_검증/조사_다른유전자/scripts"],
 "dbt": [WT+"/cpic-answer-key-drift/studies/00_debates/work/scripts",
         ROOT+"/studies/00_debates/work/scripts",
         ROOT+"/studies/00_debates/work/results/2026-12-11_mave-vep-benchmark"],
 "aig": [WT+"/ai-genomics-patterns/resources/ai-genomics-patterns/scripts"],
 "agt": [ROOT+"/resources/ai-genomics-tools/scripts"],
 "lsw": [ROOT+"/resources/lit-sweep/scripts", ROOT+"/resources/lit-sweep/combos"],
 "psa": [ROOT+"/resources/pgx-starallele/scripts"],
}


def resolve(key):
    pre, name = key.split("/", 1)
    for d in PREFIX[pre]:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    hits = []
    for d in PREFIX[pre]:
        hits += glob.glob(os.path.join(os.path.dirname(d), "**", name), recursive=True)
    return hits[0] if hits else None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    seen, body, miss, n, lines = set(), [], [], 0, 0
    for title, items in SECTIONS:
        sec = []
        for key, memo in items:
            p = resolve(key)
            if not p:
                miss.append(key); continue
            src = open(p, encoding="utf-8", errors="replace").read()
            h = hashlib.sha256(src.encode()).hexdigest()
            if h in seen:
                continue
            seen.add(h); n += 1; lines += len(src.splitlines())
            rel = p.replace(ROOT + "/", "")
            ext = os.path.splitext(p)[1].lstrip(".") or "text"
            sec.append(f"### `{os.path.basename(p)}`\n\n*{memo}*\n\n`{rel}` · "
                       f"{len(src.splitlines())} lines\n\n```{ext}\n{src.rstrip()}\n```\n")
        if sec:
            body.append(f"## {title}\n\n" + "\n".join(sec))
    head = (f"""# Research code archive

Every analysis script written for the gene-related studies, with a one-line English memo of what it
does. Generated by `build_code_archive.py` — regenerate rather than edit by hand.

**{n} files, {lines:,} lines.** Grouped by study. Duplicates across worktrees and `_hub` symlinks are
collapsed by content hash, so a script shared by two studies appears once, under the first study listed.

Not included: `resources/pkdb-dump/**` (a third-party codebase dump, not our code),
`resources/browser/br.py` (tooling), `pharmacometrics_1h/sim.py` (archived teaching material),
and the retired learning-mode folders.

""")
    open(a.out, "w", encoding="utf-8").write(head + "\n".join(body))
    print(f"{n} files, {lines} lines -> {a.out}")
    if miss:
        print("NOT FOUND:", ", ".join(miss))


if __name__ == "__main__":
    main()
