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
    # Notebook 07 · independent acquisition in Blocksworld and Gripper
    **CPU only. Run All. No GPU, tokens, downloads, uploads or prior runtime.**
    Two independent agents query applicability on separate object groundings.
    They exchange no information during acquisition. We compare local knowledge,
    merged posteriors and centrally acquired knowledge under equal query caps.
    Transfer evaluation uses four objects after learning on three objects.

    These are small hand-written domain simulators, not an IPC solver evaluation.
    Legal reset states and relational features are supplied; conjunction class and
    transition semantics are known. This tests applicability learning, not neural
    training or broad concept invention. All positive and negative outcomes are saved.
    """)
    return

@app.cell
def _(Path, base64, hashlib, importlib, sys, zlib):
    _source = zlib.decompress(base64.b64decode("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"))
    ENGINE_SHA = "080b7e8d6064a6d0a2429bb91794e6657009f9e30861183e459509dbbce79281"
    assert hashlib.sha256(_source).hexdigest() == ENGINE_SHA
    RUN_DIR = Path.cwd() / "lcar07_runs" / ENGINE_SHA[:16]
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    _file = RUN_DIR / "classical_engine.py"
    _file.write_bytes(_source)
    _name = "lcar07_" + ENGINE_SHA[:16]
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
        _rows = [r for r in _summary["metrics"] if r["local_cap"] == 24 and r["planning_budget"] == 512]
        _table = "\n".join(f"| {r['domain']} | {r['method']} | {r['success_rate']:.1%} | {r['mean_acquisition_queries']:.1f} |"
                          for r in _rows)
        mo.md("## Completed\n" + str(RESULT["records"]) + " planning evaluations.\n\n" +
              "| Domain | Method | Planning success | Mean acquisition queries |\n|---|---|---:|---:|\n" + _table +
              "\n\nQuery caps are equal for shared and central learning; actual label counts may differ. "
              "Local-only agents each have half the total cap. Exhaustive transfer applicability, "
              "all query caps, planning budgets and communication costs are exported. "
              "The same 12 tasks repeat across seeds. No significance or novelty claim is made.")
    else:
        mo.md("## Diagnostic ZIP\n" + RESULT.get("error", RESULT["stage"]))
    return

@app.cell
def _(ENGINE, RESULT, RUN_DIR, mo):
    RESULTS_ZIP = ENGINE.bundle(RUN_DIR)
    mo.vstack([mo.md(f"ZIP saved at `{RESULTS_ZIP}`, also in the runtime file browser. "
                    "Download before shutdown. The simulator, learner, query traces and all results are bundled."),
               mo.download(data=lambda: open(RESULTS_ZIP, "rb"), filename=RESULTS_ZIP.name,
                           mimetype="application/zip", label="Download results ZIP")])
    return (RESULTS_ZIP,)

if __name__ == "__main__":
    app.run()
