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
    # Notebook 10 · external-workload contract-repair pilot
    **Enable the Molab GPU and Run All. No mode switch or intermediate buttons.**

    This downloads pinned SkillCraft helper/evaluator source, fetches JSONPlaceholder
    observations, and uses your GPU for source selector induction and contract repair.
    No paid LLM API key is needed. Leave HF_TOKEN blank for the public model.
    Constrained decoding permits only type-compatible observed selectors. Source/repair observations use user 1; strict final checks use users 2 and 3.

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
    CONFIG = {'version': '10.1',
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
    ENGINE_SHA = "a374389fab34969a56929527edcfacafb46fe6bfd283bf5300ee576c1d5a2d7d"
    assert hashlib.sha256(_source).hexdigest() == ENGINE_SHA
    UPSTREAM_MANIFEST = json.loads('{"repository": "https://github.com/shiqichen17/SkillCraft", "revision": "0a9ba8808ba49bbc7bd40ad2e853896b8c3d4764", "files": {"utils/aux_tools/jsonplaceholder_tools.py": {"sha256": "2cfaca4f9a9c78a1da236e25341419aa3541303cf6e1f117066d7e03dca5bcf1", "bytes": 42238}, "tasks/scaled_tasks/eval_utils.py": {"sha256": "1bde4b718c7e2f35e14967897f904e2373783f06c5642667c28a172a82202778", "bytes": 24737}, "tasks/scaled_tasks/jsonplaceholder-blog-analyzer/e1/docs/task.md": {"sha256": "57e24068db28a5a789a7a098e4ab0e7dea4e54cd307af4223aec5906177c36ac", "bytes": 1708}, "tasks/scaled_tasks/jsonplaceholder-blog-analyzer/e1/evaluation/main.py": {"sha256": "2bc2d1b63a34fe7e229bd4a5a8cf5e5ee427d9e448085cdba8470bb3c771b381", "bytes": 3969}}}')
    _run_hash = hashlib.sha256((json.dumps(CONFIG, sort_keys=True) + ENGINE_SHA +
                                UPSTREAM_MANIFEST["revision"]).encode()).hexdigest()[:16]
    RUN_DIR = Path.cwd() / "lcar10_runs" / _run_hash
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    _file = RUN_DIR / "constrained_contract_engine.py"
    _file.write_bytes(_source)
    _spec = importlib.util.spec_from_file_location("lcar10_" + _run_hash, _file)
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
                         temperature=CONFIG["temperature"], secret=HF_TOKEN, grammar_factory=ENGINE.SelectorGrammar, option_factory=ENGINE.selector_options):
                started = time.perf_counter()
                try:
                    tensorlib.manual_seed(seed)
                    inputs = tokenizer.apply_chat_template([{ "role": "user", "content": prompt}],
                               tokenize=True, add_generation_prompt=True, return_tensors="pt").to(model.device)
                    if int(inputs.shape[-1]) > max_input:
                        raise ValueError("Prompt exceeds the explicit input-token cap")
                    grammar = grammar_factory(tokenizer, option_factory(prompt))
                    prompt_length = int(inputs.shape[-1])
                    def allowed_tokens(batch_id, token_ids):
                        return grammar.allowed(token_ids.tolist()[prompt_length:])
                    with tensorlib.inference_mode():
                        output = model.generate(inputs, do_sample=True, temperature=temperature, top_p=0.95,
                                   max_new_tokens=max_new_tokens, pad_token_id=tokenizer.eos_token_id,
                                   prefix_allowed_tokens_fn=allowed_tokens)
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
