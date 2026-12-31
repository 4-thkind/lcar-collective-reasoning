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
    return Path, base64, hashlib, importlib, json, mo, platform, subprocess, sys, time, zlib

@app.cell
def _(mo):
    mo.md("""
    # Notebook 12 · nested-helper program repair
    **Enable the Molab GPU and Run All. No mode setting or intermediate buttons.**

    Uses pinned sanitized MBPP tasks and Qwen2.5-7B-Instruct on the GPU.
    Supports nested helpers, bounded loops and lambda sort keys. Excludes every Notebook 11 task ID.
    Compares fresh resampling, unrestricted repair, regression-preserving repair,
    and localized function-body patches under the same call budget. A patch is merged into its original scope.
    Two public assertions guide repair. Remaining assertions are withheld from
    every prompt and evaluated only after all methods freeze their candidates.

    This is a restricted-Python adaptation, not canonical MBPP or a novelty claim.
    Public benchmark contamination is uncontrolled; few withheld assertions are
    not a correctness proof. Trace localization and regression checks are known techniques.
    Generated code runs in restricted, resource-capped children on Linux;
    this is not a general-purpose OS sandbox. Do not relax the restrictions.
    No API purchase is needed; HF_TOKEN may remain blank.
    """)
    return

@app.cell
def _():
    HF_TOKEN = ""  # Optional. A pasted token stays out of result archives.
    CONFIG = {'version': '12.1',
     'model': 'Qwen/Qwen2.5-7B-Instruct',
     'model_revision': 'a09a35458c702b33eeacc393d103063234e8bc28',
     'max_new_tokens': 768,
     'max_input_tokens': 12000,
     'temperature': 0.2,
     'seeds': [7, 19, 41],
     'max_calls': 3,
     'dev_tasks': 6,
     'test_tasks': 24,
     'fixture_only': False,
     'exclude_task_ids': [562,
                          556,
                          560,
                          566,
                          586,
                          590,
                          434,
                          58,
                          478,
                          422,
                          397,
                          285,
                          479,
                          77,
                          19,
                          240,
                          99,
                          284,
                          280,
                          459,
                          475,
                          108,
                          116,
                          419,
                          142,
                          95,
                          80,
                          247,
                          145,
                          461],
     'selection_salt': 'lcar12:fresh',
     'language': 'restricted-python-v12-nested-while-lambda'}
    return CONFIG, HF_TOKEN

@app.cell
def _(CONFIG, Path, base64, hashlib, importlib, json, sys, zlib):
    _payloads = {'program_repair_engine.py': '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', 'program_worker.py': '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'}
    _hashes = {'program_repair_engine.py': 'e3de3a711c423eca237966ed13ada530624f39e5351df559bfa2c377b86d8892', 'program_worker.py': 'df996a0d19112481797e8912540edd51280d6e4a1cc341c8b3ec080a45e46939'}
    ENGINE_SHA = hashlib.sha256(json.dumps(_hashes, sort_keys=True).encode()).hexdigest()
    _run_hash = hashlib.sha256((json.dumps(CONFIG, sort_keys=True) + ENGINE_SHA).encode()).hexdigest()[:16]
    RUN_DIR = Path.cwd() / "lcar12_runs" / _run_hash
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    for _name, _payload in _payloads.items():
        _source = zlib.decompress(base64.b64decode(_payload))
        assert hashlib.sha256(_source).hexdigest() == _hashes[_name]
        (RUN_DIR / _name).write_bytes(_source)
    _spec = importlib.util.spec_from_file_location("lcar12_" + _run_hash, RUN_DIR / "program_repair_engine.py")
    ENGINE = importlib.util.module_from_spec(_spec)
    sys.modules[_spec.name] = ENGINE
    _spec.loader.exec_module(ENGINE)
    ENGINE.prepare(RUN_DIR)
    ENGINE.save(RUN_DIR / "config.json", CONFIG)
    return ENGINE, ENGINE_SHA, RUN_DIR

@app.cell
def _(CONFIG, ENGINE, RUN_DIR, time):
    TASKS = []
    _started = time.perf_counter()
    try:
        _worker = ENGINE.worker_module(RUN_DIR / "program_worker.py")
        _smoke = ENGINE.run_tests(RUN_DIR / "program_worker.py", "def identity(x):\n    return x\n", ["assert identity(3) == 3"])
        if not _smoke["all_passed"]:
            raise RuntimeError("Restricted child execution preflight failed: " + str(_smoke))
        _rows = ENGINE.fetch_dataset(RUN_DIR)
        TASKS, _exclusions = ENGINE.select_tasks(_rows, CONFIG, _worker)
        SETUP = {"stage": "ready", "dataset_revision": ENGINE.REVISION, "dataset_git_blob": ENGINE.BLOB,
                 "selection": "hash-ranked syntax-eligible tasks in official validation/test ID ranges",
                 "task_ids": [t["task_id"] for t in TASKS], "exclusions": _exclusions,
                 "reference_solutions_used": False}
    except Exception as _error:
        TASKS = []
        SETUP = {"stage": "external_setup_failed", "error": type(_error).__name__ + ": " + str(_error)}
        print("External setup failed. GPU load skipped; a diagnostic ZIP will still be exported.", flush=True)
    SETUP["seconds"] = time.perf_counter() - _started
    ENGINE.save(RUN_DIR / "setup.json", SETUP)
    ENGINE.bundle(RUN_DIR)
    return SETUP, TASKS

@app.cell
def _(CONFIG, ENGINE, ENGINE_SHA, HF_TOKEN, RUN_DIR, SETUP, platform, subprocess, sys, time):
    GENERATE = None
    RUNTIME = {"python": sys.version, "platform": platform.platform(), "engine_sha256": ENGINE_SHA}
    if SETUP["stage"] == "ready":
        try:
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
                subprocess.run([sys.executable, "-m", "pip", "install", *_install], check=True, timeout=900)
            import torch
            import transformers
            from transformers import AutoModelForCausalLM, AutoTokenizer
            if not torch.cuda.is_available():
                raise RuntimeError("Enable the Molab CUDA GPU and Run All again.")
            _started = time.perf_counter()
            _auth = {"token": HF_TOKEN} if HF_TOKEN else {}
            _tokenizer = AutoTokenizer.from_pretrained(CONFIG["model"], revision=CONFIG["model_revision"], **_auth)
            _model = AutoModelForCausalLM.from_pretrained(CONFIG["model"], revision=CONFIG["model_revision"],
                       torch_dtype=torch.bfloat16, device_map="auto", attn_implementation="sdpa", **_auth)
            _model.eval()
            def GENERATE(prompt, seed, tokenizer=_tokenizer, model=_model, tensorlib=torch,
                         max_new_tokens=CONFIG["max_new_tokens"], max_input=CONFIG["max_input_tokens"],
                         temperature=CONFIG["temperature"], secret=HF_TOKEN):
                started = time.perf_counter()
                try:
                    tensorlib.manual_seed(seed)
                    inputs = tokenizer.apply_chat_template([{ "role": "user", "content": prompt}],
                               tokenize=True, add_generation_prompt=True, return_tensors="pt").to(model.device)
                    if int(inputs.shape[-1]) > max_input:
                        raise ValueError("Prompt exceeds the explicit input-token cap")
                    with tensorlib.inference_mode():
                        output = model.generate(inputs, do_sample=True, temperature=temperature, top_p=0.95,
                                   max_new_tokens=max_new_tokens, pad_token_id=tokenizer.eos_token_id)
                    generated = output[0, inputs.shape[-1]:]
                    return {"text": tokenizer.decode(generated, skip_special_tokens=True),
                            "input_tokens": int(inputs.shape[-1]), "output_tokens": int(generated.shape[-1]),
                            "seconds": time.perf_counter() - started, "seed": seed}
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
            RUNTIME.update(stage="gpu_setup_failed", error=type(_error).__name__ + ": " + _message)
    else:
        RUNTIME.update(stage="skipped_external_setup_failure")
    ENGINE.save(RUN_DIR / "runtime.json", RUNTIME)
    ENGINE.bundle(RUN_DIR)
    return GENERATE, RUNTIME

@app.cell
def _(CONFIG, ENGINE, GENERATE, RUN_DIR, RUNTIME, SETUP, TASKS):
    if GENERATE is None:
        RESULT = {"stage": "not_run", "error": RUNTIME.get("error", SETUP.get("error", "Model unavailable"))}
        ENGINE.save(RUN_DIR / "status.json", RESULT)
    else:
        try:
            RESULT = ENGINE.run(CONFIG, RUN_DIR, TASKS, GENERATE)
        except Exception as _error:
            RESULT = {"stage": "experiment_failed", "error": type(_error).__name__ + ": " + str(_error)}
            ENGINE.save(RUN_DIR / "errors.json", RESULT)
            ENGINE.save(RUN_DIR / "status.json", RESULT)
    ENGINE.bundle(RUN_DIR)
    return (RESULT,)

@app.cell
def _(ENGINE, RESULT, RUN_DIR, mo):
    if RESULT["stage"] == "completed":
        _summary = ENGINE.read(RUN_DIR / "summary.json")
        mo.vstack([mo.md("## Completed · public plus withheld assertion success\n"
                        "Task seeds are repeated measurements, not independent tasks. "
                        "Inspect function counts, invalid outputs and recovery rates before comparing methods. "
                        "Generation errors: " + str(RESULT["generation_errors"])),
                   mo.ui.table(_summary["metrics"])])
    else:
        mo.md("## Diagnostic export\n" + RESULT.get("error", RESULT["stage"]) +
              "\nDownload the ZIP below; partial progress is retained.")
    return

@app.cell
def _(ENGINE, RESULT, RUN_DIR, mo):
    RESULTS_ZIP = ENGINE.bundle(RUN_DIR)
    mo.vstack([mo.md(f"Results ZIP: `{RESULTS_ZIP}`. It also appears in the runtime file browser. "
                    "Save it in the Desktop research folder. The runtime can then be shut down; "
                    "the ZIP includes code, prompts, traces, frozen candidates and costs."),
               mo.download(data=lambda: open(RESULTS_ZIP, "rb"), filename=RESULTS_ZIP.name,
                           mimetype="application/zip", label="Download results ZIP")])
    return (RESULTS_ZIP,)

if __name__ == "__main__":
    app.run()
