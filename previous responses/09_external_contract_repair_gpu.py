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
    # Notebook 09 · external-workload contract-repair pilot
    **Enable the Molab GPU and Run All. No mode switch or intermediate buttons.**

    This downloads pinned SkillCraft helper/evaluator source, fetches JSONPlaceholder
    observations, and uses your GPU for source selector induction and contract repair.
    No paid LLM API key is needed. Leave HF_TOKEN blank for the public model.
    Source/repair observations use user 1; strict final checks use users 2 and 3.

    This is an **adapted, one-family external workload with synthetic interface shifts**,
    not a full SkillCraft runner or benchmark reproduction. A fixed composition sketch
    is supplied; the model learns typed JSON selectors, never executes generated Python.
    The official evaluator is retained unchanged and scored separately from stricter
    field/unit/arithmetic checks. Its source and hidden user responses never enter prompts.

    Same-information pooled repair is a required control. No novelty, certification,
    statistical-significance or collective-performance advantage is assumed.
    """)
    return

@app.cell
def _():
    HF_TOKEN = ""  # Optional. Do not share this notebook if you paste a real token here.
    CONFIG = {'version': '09.1',
     'seeds': [7, 19, 41],
     'max_repair_calls': 6,
     'model': 'Qwen/Qwen2.5-7B-Instruct',
     'model_revision': 'a09a35458c702b33eeacc393d103063234e8bc28',
     'max_new_tokens': 512,
     'max_input_tokens': 12000,
     'temperature': 0.2,
     'fixture_only': False,
     'source_users': [1],
     'evaluation_users': [2, 3],
     'conditions': ['unchanged',
                    'identity_rename',
                    'activity_rename',
                    'fraction_wrapper',
                    'combined',
                    'irrelevant_metadata'],
     'methods': ['blind',
                 'full_relearn',
                 'per_skill_cegis',
                 'dependency_scoped',
                 'pooled_same_info'],
     'benchmark_scope': 'adapted one-family external workload; synthetic recipient shifts',
     'original_runner_reproduced': False}
    return CONFIG, HF_TOKEN

@app.cell
def _(CONFIG, Path, base64, hashlib, importlib, json, sys, zlib):
    _source = zlib.decompress(base64.b64decode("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"))
    ENGINE_SHA = "4129ac6776f8adf1a70157c12d1d67a2e3fab27cd2d53290df0b75a5b91dbc28"
    assert hashlib.sha256(_source).hexdigest() == ENGINE_SHA
    UPSTREAM_MANIFEST = json.loads('{"repository": "https://github.com/shiqichen17/SkillCraft", "revision": "0a9ba8808ba49bbc7bd40ad2e853896b8c3d4764", "files": {"utils/aux_tools/jsonplaceholder_tools.py": {"sha256": "2cfaca4f9a9c78a1da236e25341419aa3541303cf6e1f117066d7e03dca5bcf1", "bytes": 42238}, "tasks/scaled_tasks/eval_utils.py": {"sha256": "1bde4b718c7e2f35e14967897f904e2373783f06c5642667c28a172a82202778", "bytes": 24737}, "tasks/scaled_tasks/jsonplaceholder-blog-analyzer/e1/docs/task.md": {"sha256": "57e24068db28a5a789a7a098e4ab0e7dea4e54cd307af4223aec5906177c36ac", "bytes": 1708}, "tasks/scaled_tasks/jsonplaceholder-blog-analyzer/e1/evaluation/main.py": {"sha256": "2bc2d1b63a34fe7e229bd4a5a8cf5e5ee427d9e448085cdba8470bb3c771b381", "bytes": 3969}}}')
    _run_hash = hashlib.sha256((json.dumps(CONFIG, sort_keys=True) + ENGINE_SHA +
                                UPSTREAM_MANIFEST["revision"]).encode()).hexdigest()[:16]
    RUN_DIR = Path.cwd() / "lcar09_runs" / _run_hash
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    _file = RUN_DIR / "external_contract_engine.py"
    _file.write_bytes(_source)
    _spec = importlib.util.spec_from_file_location("lcar09_" + _run_hash, _file)
    ENGINE = importlib.util.module_from_spec(_spec)
    sys.modules[_spec.name] = ENGINE
    _spec.loader.exec_module(ENGINE)
    ENGINE.prepare_results(RUN_DIR)
    ENGINE.save(RUN_DIR / "config.json", CONFIG)
    ENGINE.save(RUN_DIR / "upstream_manifest.json", UPSTREAM_MANIFEST)
    _checks = ENGINE.quick_checks()
    assert _checks["status"] == "passed"
    return ENGINE, ENGINE_SHA, RUN_DIR, UPSTREAM_MANIFEST

@app.cell
def _(ENGINE, RUN_DIR, UPSTREAM_MANIFEST, hashlib, json, time):
    DATA = None
    EVALUATOR = None
    TASK_PROMPT = ""
    _started = time.perf_counter()
    try:
        _assets = ENGINE.fetch_assets(UPSTREAM_MANIFEST, RUN_DIR / "upstream")
        _provider = ENGINE.LiveProvider(RUN_DIR / "http_cache.json")
        _backend = ENGINE.load_tools(_assets["utils/aux_tools/jsonplaceholder_tools.py"], _provider)
        DATA = ENGINE.collect_data(_backend, [1, 2, 3])
        EVALUATOR = ENGINE.load_evaluator(_assets["tasks/scaled_tasks/eval_utils.py"],
              _assets["tasks/scaled_tasks/jsonplaceholder-blog-analyzer/e1/evaluation/main.py"], RUN_DIR)
        TASK_PROMPT = _assets["tasks/scaled_tasks/jsonplaceholder-blog-analyzer/e1/docs/task.md"]
        ENGINE.save(RUN_DIR / "source_tools.json", DATA)
        SETUP = {"stage": "ready", "http_calls": _provider.http_calls, "setup_http_cache_hits": _provider.cache_hits,
                 "tool_observations": 9, "data_sha256": hashlib.sha256(json.dumps(DATA, sort_keys=True).encode()).hexdigest(),
                 "upstream_revision": UPSTREAM_MANIFEST["revision"], "original_runner_reproduced": False}
    except Exception as _error:
        DATA = None
        SETUP = {"stage": "external_setup_failed", "error": type(_error).__name__ + ": " + str(_error)}
        print("External setup failed; skipping the model and continuing to diagnostic ZIP export.", flush=True)
    SETUP["seconds"] = time.perf_counter() - _started
    ENGINE.save(RUN_DIR / "setup.json", SETUP)
    ENGINE.bundle(RUN_DIR)
    return DATA, EVALUATOR, SETUP, TASK_PROMPT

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
def _(CONFIG, DATA, ENGINE, EVALUATOR, GENERATE, HF_TOKEN, RUN_DIR, RUNTIME, SETUP, TASK_PROMPT):
    if GENERATE is None:
        RESULT = {"stage": "not_run", "records": 0, "error": RUNTIME.get("error", SETUP.get("error", RUNTIME["stage"]))}
        ENGINE.save(RUN_DIR / "status.json", RESULT)
    else:
        try:
            RESULT = ENGINE.run(CONFIG, RUN_DIR, DATA, GENERATE, EVALUATOR, TASK_PROMPT)
        except Exception as _error:
            _message = str(_error)
            if HF_TOKEN:
                _message = _message.replace(HF_TOKEN, "[REDACTED]")
            RESULT = {"stage": "experiment_failed", "error": type(_error).__name__ + ": " + _message}
            ENGINE.save(RUN_DIR / "errors.json", RESULT)
            ENGINE.save(RUN_DIR / "status.json", RESULT)
    ENGINE.bundle(RUN_DIR)
    return (RESULT,)

@app.cell
def _(ENGINE, RESULT, RUN_DIR, mo):
    if RESULT["stage"] == "completed":
        _summary = ENGINE.read(RUN_DIR / "summary.json")
        _rows = _summary["metrics"]
        _table = "\n".join(f"| {r['condition']} | {r['method']} | {r['strict_success']:.1%} | {r['mean_repair_model_calls']:.1f} |" for r in _rows)
        _failed = RESULT.get("failed_source_seeds", [])
        mo.md("## Finished\n**Source-induction failures: " + str(_failed) + "**. " +
              ("**OFFLINE FIXTURE OUTPUT, not GPU/external results.**\n" if _summary["fixture_only"] else "") +
              "\n| Recipient condition | Method | Strict success | Logical repair calls |\n|---|---|---:|---:|\n" + _table +
              "\n\nOfficial evaluator scores are separate in records.json. Logical calls/token charges include inference-cache hits; "
              "actual uncached calls and setup HTTP counts are also exported. This adapted pilot is not the original benchmark runner. "
              "No statistical significance or novel contribution is inferred from a table alone.")
    else:
        mo.md("## Diagnostic export\nThe experiment did not run to completion: " + RESULT.get("error", RESULT["stage"]) +
              "\nDownload the ZIP below. Partial data, model responses and status are retained.")
    return

@app.cell
def _(ENGINE, RESULT, RUN_DIR, mo):
    RESULTS_ZIP = ENGINE.bundle(RUN_DIR)
    mo.vstack([mo.md(f"Results ZIP saved at `{RESULTS_ZIP}` and visible in the runtime file browser. "
                    "Save it into the Desktop research folder. After downloading, you may shut down the runtime. "
                    "All small state needed for analysis is included; no old GPU session is required."),
               mo.download(data=lambda: open(RESULTS_ZIP, "rb"), filename=RESULTS_ZIP.name,
                           mimetype="application/zip", label="Download results ZIP")])
    return (RESULTS_ZIP,)

if __name__ == "__main__":
    app.run()
