# /// script
# requires-python = ">=3.11"
# dependencies = ["marimo>=0.25.1,<0.26"]
# ///
import marimo
__generated_with = "0.25.1"
app = marimo.App(width="full")

@app.cell
def _():
    import marimo as mo
    import base64
    import hashlib
    import importlib.util
    import json
    import sys
    import zlib
    from pathlib import Path
    return Path, base64, hashlib, importlib, json, mo, sys, zlib

@app.cell
def _(mo):
    mo.md("""
    # Notebook 08 · heterogeneous executable contracts
    **CPU only. Run All. No GPU, tokens, model downloads, uploads or old runtime.**
    Six finite APIs have genuinely changed action meanings or applicability.
    Test blind skill reuse, validate-only, fresh contract learning and bounded
    counterexample-guided program repair with and without source information.
    The same-information pooled repair control must match; no collective advantage
    is assumed. Out-of-codebook effects should be rejected when evidence contradicts
    every candidate, but undetected mismatches are retained as failures.

    Four public specification inputs guide synthesis. The other twelve inputs
    evaluate one frozen output program. Passing four examples is NOT a certificate.
    Query states may overlap states seen during evaluation; final program workloads,
    rather than untouched state labels, are held out. This is a finite synthetic
    mechanism diagnostic, not an external benchmark or new algorithm claim.
    """)
    return

@app.cell
def _(Path, base64, hashlib, importlib, sys, zlib):
    _source = zlib.decompress(base64.b64decode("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"))
    ENGINE_SHA = "4236d65c390239b70db008cc3eed9724ce493322239a708e1593371c34d7d967"
    assert hashlib.sha256(_source).hexdigest() == ENGINE_SHA
    RUN_DIR = Path.cwd() / "lcar08_runs" / ENGINE_SHA[:16]
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    _file = RUN_DIR / "contract_engine.py"
    _file.write_bytes(_source)
    _name = "lcar08_" + ENGINE_SHA[:16]
    _spec = importlib.util.spec_from_file_location(_name, _file)
    ENGINE = importlib.util.module_from_spec(_spec)
    sys.modules[_name] = ENGINE
    _spec.loader.exec_module(ENGINE)
    return ENGINE, ENGINE_SHA, RUN_DIR

@app.cell
def _(ENGINE, RUN_DIR):
    try:
        RESULT = ENGINE.run(RUN_DIR)
    except Exception as _error:
        RESULT = {"stage": "failed", "error": type(_error).__name__ + ": " + str(_error)}
        ENGINE.save(RUN_DIR / "errors.json", RESULT)
        ENGINE.save(RUN_DIR / "status.json", RESULT)
    ENGINE.bundle(RUN_DIR)
    return (RESULT,)

@app.cell
def _(RESULT, RUN_DIR, json, mo):
    if RESULT["stage"] == "completed":
        _summary = json.loads((RUN_DIR / "summary.json").read_text(encoding="utf-8"))
        _rows = [r for r in _summary["metrics"] if r["query_cap"] == 24 and r["method"] in
                 ["blind_transfer", "scratch_active", "cegis_source_prior"]]
        _table = "\n".join(f"| {r['family']} | {r['method']} | {r['workload_success']:.1%} | {r['mean_oracle_calls']:.1f} |"
                          for r in _rows)
        mo.md("## Completed\n" + str(RESULT["records"]) + " frozen program workloads.\n\n" +
              "| Recipient family | Method | Entire workload correct | Mean API queries |\n|---|---|---:|---:|\n" + _table +
              "\n\nAll caps, abstentions, failed calls and public-fit/hidden-failure cases are exported. "
              "Same-information pooled repair is identical. Unknown contracts and incorrect returned programs "
              "are not silently counted as successes. No significance, general certification or novelty claim.")
    else:
        mo.md("## Diagnostic ZIP\n" + RESULT.get("error", RESULT["stage"]))
    return

@app.cell
def _(ENGINE, RESULT, RUN_DIR, mo):
    RESULTS_ZIP = ENGINE.bundle(RUN_DIR)
    mo.vstack([mo.md(f"ZIP saved at `{RESULTS_ZIP}`, also in the runtime file browser. "
                    "Download before shutdown; source, contracts, observations, candidate programs and workloads are bundled."),
               mo.download(data=lambda: open(RESULTS_ZIP, "rb"), filename=RESULTS_ZIP.name,
                           mimetype="application/zip", label="Download results ZIP")])
    return (RESULTS_ZIP,)

if __name__ == "__main__":
    app.run()
