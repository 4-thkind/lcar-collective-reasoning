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
    import platform
    import subprocess
    import sys
    import time
    import zlib
    from pathlib import Path
    return (Path, base64, hashlib, importlib, json, mo, platform, subprocess, sys, time, zlib)


@app.cell
def _(mo):
    mo.md("""
    # Notebook 03 · contextual concept learning and revision
    **Enable the Molab GPU, then Run All. No mode changes or intermediate buttons.**

    This is a new experiment: two six-switch chains, context-dependent rules,
    held-out goal combinations, and a separate unseen-rule-family evaluation.
    Concept applicability is learned from executions and revised with counterexamples.
    Strong controls include long frequency libraries, single-agent union retrieval,
    a conventional union ensemble, random feedback and an exact-rule oracle.

    Model responses use simple action lines; malformed or non-novel batches receive
    up to three automatic attempts. Every attempt is saved. If model proposals still
    fail, the final report explicitly labels the run; controls are not called model results.
    No prior notebook runtime or uploaded dataset is needed. Only this file is required.
    """)
    return


@app.cell
def _():
    HF_TOKEN = ""  # Optional for this public model; leave blank unless needed.
    CONFIG = {'version': '03.1',
     'model': 'Qwen/Qwen2.5-7B-Instruct',
     'model_revision': 'a09a35458c702b33eeacc393d103063234e8bc28',
     'seeds': [7, 19, 41],
     'chain_width': 6,
     'train_per_agent': 48,
     'transfer_tasks': 20,
     'calibration_states': 48,
     'feedback_states': 96,
     'feedback_updates': 32,
     'eval_per_stratum': 64,
     'max_library': 6,
     'max_proposals': 6,
     'max_attempts': 3,
     'max_new_tokens': 320,
     'work_budgets': [256, 768, 2048],
     'selection_budget': 768,
     'tree_depth': 5,
     'macro_top_k': 3,
     'guard_threshold': 0.4,
     'fixture_only': False}
    return CONFIG, HF_TOKEN


@app.cell
def _(CONFIG, Path, base64, hashlib, importlib, json, sys, zlib):
    _payload = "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"
    _source = zlib.decompress(base64.b64decode(_payload))
    SOURCE_SHA = "b404dc6b8d814c3469bc3467f93529f867380313474d4a7af9f669aab9a251b9"
    assert hashlib.sha256(_source).hexdigest() == SOURCE_SHA, "Embedded engine checksum mismatch"
    _run_hash = hashlib.sha256((json.dumps(CONFIG, sort_keys=True) + SOURCE_SHA).encode()).hexdigest()[:16]
    RUN_DIR = Path.cwd() / "lcar03_runs" / _run_hash
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    _engine_file = RUN_DIR / "contextual_engine.py"
    _engine_file.write_bytes(_source)
    _spec = importlib.util.spec_from_file_location("lcar03_" + _run_hash, _engine_file)
    ENGINE = importlib.util.module_from_spec(_spec)
    sys.modules[_spec.name] = ENGINE
    _spec.loader.exec_module(ENGINE)
    ENGINE.save(RUN_DIR / "config.json", CONFIG)
    return ENGINE, RUN_DIR, SOURCE_SHA


@app.cell
def _(CONFIG, ENGINE, RUN_DIR, mo):
    SELF_CHECK = ENGINE.quick_checks()
    PREFLIGHT = ENGINE.preflight(CONFIG)
    ENGINE.save(RUN_DIR / "selfcheck.json", SELF_CHECK)
    ENGINE.save(RUN_DIR / "preflight.json", PREFLIGHT)
    ENGINE.bundle(RUN_DIR)
    mo.md("CPU preflight complete. Development-only budget check: **" +
          ("non-saturated" if PREFLIGHT["non_saturated"] else "FAILED: saturated or universally unsolved") +
          "**. No test outcomes were used to choose settings.")
    return PREFLIGHT, SELF_CHECK


@app.cell
def _(CONFIG, ENGINE, HF_TOKEN, PREFLIGHT, RUN_DIR, SELF_CHECK, SOURCE_SHA,
      importlib, platform, subprocess, sys, time):
    GENERATE = None
    RUNTIME = {"python": sys.version, "platform": platform.platform(), "engine_sha256": SOURCE_SHA}
    try:
        if SELF_CHECK["status"] != "passed" or not PREFLIGHT["non_saturated"]:
            raise RuntimeError("CPU preflight rejected this configuration; see preflight.json. No model was downloaded.")
        from importlib.metadata import PackageNotFoundError as _PackageNotFoundError
        from importlib.metadata import version as _version
        _requirements = {"torch": ("torch>=2.7", (2, 7)),
                         "transformers": ("transformers>=4.45,<5", (4, 45)),
                         "accelerate": ("accelerate>=1", (1, 0)),
                         "safetensors": ("safetensors>=0.4", (0, 4))}
        _install = []
        for _name, (_requirement, _minimum) in _requirements.items():
            try:
                _installed = tuple(int(x) for x in _version(_name).split("+")[0].split(".")[:2])
                if _installed < _minimum or (_name == "transformers" and _installed[0] >= 5):
                    _install.append(_requirement)
            except _PackageNotFoundError:
                _install.append(_requirement)
        if _install:
            print("Installing inference dependencies on the remote runtime...", flush=True)
            subprocess.run([sys.executable, "-m", "pip", "install", *_install], check=True, timeout=900)
        import torch
        import transformers
        from transformers import AutoModelForCausalLM, AutoTokenizer
        if not torch.cuda.is_available():
            raise RuntimeError("Molab CUDA GPU is off. Enable it and run all cells again.")
        _started = time.perf_counter()
        _auth = {"token": HF_TOKEN} if HF_TOKEN else {}
        print("Loading " + CONFIG["model"] + "...", flush=True)
        _tokenizer = AutoTokenizer.from_pretrained(CONFIG["model"], revision=CONFIG["model_revision"], **_auth)
        _model = AutoModelForCausalLM.from_pretrained(CONFIG["model"], torch_dtype=torch.bfloat16,
                    revision=CONFIG["model_revision"], device_map="auto", attn_implementation="sdpa", **_auth)
        _model.eval()

        def GENERATE(prompt, tokenizer=_tokenizer, model=_model, tensorlib=torch,
                     max_new_tokens=CONFIG["max_new_tokens"], secret=HF_TOKEN):
            started = time.perf_counter()
            try:
                inputs = tokenizer.apply_chat_template([{ "role": "user", "content": prompt}],
                            tokenize=True, add_generation_prompt=True, return_tensors="pt").to(model.device)
                with tensorlib.inference_mode():
                    output = model.generate(inputs, do_sample=False, max_new_tokens=max_new_tokens,
                                            pad_token_id=tokenizer.eos_token_id)
                generated = output[0, inputs.shape[-1]:]
                return {"text": tokenizer.decode(generated, skip_special_tokens=True),
                        "input_tokens": int(inputs.shape[-1]), "output_tokens": int(generated.shape[-1]),
                        "seconds": time.perf_counter() - started}
            except Exception as error:
                message = str(error)
                if secret:
                    message = message.replace(secret, "[REDACTED]")
                raise RuntimeError(message) from None

        RUNTIME.update(stage="ready", device=torch.cuda.get_device_name(0), torch=torch.__version__,
                       cuda=torch.version.cuda, transformers=transformers.__version__,
                       model_commit=getattr(_model.config, "_commit_hash", None),
                       load_seconds=time.perf_counter() - _started)
    except Exception as _error:
        GENERATE = None
        _message = str(_error)
        if HF_TOKEN:
            _message = _message.replace(HF_TOKEN, "[REDACTED]")
        RUNTIME.update(stage="setup_failed", error=type(_error).__name__ + ": " + _message)
        print("Setup failed; continuing to the diagnostic ZIP export.", flush=True)
    ENGINE.save(RUN_DIR / "runtime.json", RUNTIME)
    ENGINE.bundle(RUN_DIR)
    return GENERATE, RUNTIME


@app.cell
def _(CONFIG, ENGINE, GENERATE, HF_TOKEN, RUN_DIR, RUNTIME):
    if GENERATE is None:
        RESULT = {"stage": "setup_failed", "records": 0, "error": RUNTIME.get("error", "No generator")}
        ENGINE.save(RUN_DIR / "status.json", RESULT)
    else:
        try:
            RESULT = ENGINE.run(CONFIG, RUN_DIR, GENERATE)
        except Exception as _error:
            _message = str(_error)
            if HF_TOKEN:
                _message = _message.replace(HF_TOKEN, "[REDACTED]")
            RESULT = {"stage": "experiment_failed", "error": type(_error).__name__ + ": " + _message}
            ENGINE.save(RUN_DIR / "errors.json", RESULT)
            ENGINE.save(RUN_DIR / "status.json", RESULT)
            print("Experiment stopped; saved partial results will be included in the ZIP.", flush=True)
    ENGINE.bundle(RUN_DIR)
    return (RESULT,)


@app.cell
def _(CONFIG, ENGINE, RESULT, RUN_DIR, mo):
    if RESULT["stage"] == "completed":
        _metrics = ENGINE.read_json(RUN_DIR / "summary.json")["metrics"]
        _largest = max(CONFIG["work_budgets"])
        _rows = [m for m in _metrics if m["budget"] == _largest]
        _table = "\n".join(f"| {m['stratum']} | {m['variant']} | {m['success_rate']:.1%} | {m['mean_work']:.1f} |" for m in _rows)
        mo.md("## Completed\n" + RESULT["model_stage"] +
              "\n\n| Held-out stratum | Method | Success | Mean counted work |\n|---|---|---:|---:|\n" + _table +
              "\n\nAll budgets, individual plans, guards, retries and costs are in the ZIP. "
              "Counted work is an explicit operation proxy, not FLOPs or equal wall time. "
              "Three seeds are preliminary evidence. Novelty and a performance advantage are not assumed.")
    else:
        mo.md("## Diagnostic export\nThe experiment did not complete: " + RESULT.get("error", RESULT["stage"]) +
              "\n\nDownload the ZIP below so the failure and any completed work can be inspected.")
    return


@app.cell
def _(ENGINE, RESULT, RUN_DIR, mo):
    RESULTS_ZIP = ENGINE.bundle(RUN_DIR)
    mo.vstack([mo.md(f"### Download and finish\nSaved at `{RESULTS_ZIP}`. "
                    "The same ZIP is visible in the runtime file browser. Save it in the Desktop research folder. "
                    "After downloading it, you may shut down this runtime; no old session is needed for analysis."),
               mo.download(data=lambda: open(RESULTS_ZIP, "rb"), filename=RESULTS_ZIP.name,
                           mimetype="application/zip", label="Download results ZIP")])
    return (RESULTS_ZIP,)


if __name__ == "__main__":
    app.run()
