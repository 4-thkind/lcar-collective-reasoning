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
    # Notebook 13 · complementary agents and executable skill exchange
    **Enable Molab GPU and Run All. No intermediate buttons or mode changes.**

    Agent A and B learn from separate official-training task pools. They retain
    independent executable skill memories using the same pinned Qwen checkpoint.
    New recipient tasks compare no exchange, share all, selective exchange,
    revision-disabled exchange, and strong pooled/retrieved/joint central controls.
    Actual executed foreign skills, source costs, recipient costs and message bytes
    are recorded. Only one publicly selected output is graded per condition.

    This is an adapted MBPP skill-transfer experiment, not an official score,
    distinct model weights, a novelty claim or proof of collaborative benefit.
    Public contamination is uncontrolled; recipient tasks may need no donated skills.
    Finite observed contracts do not prove applicability. Report zero transfer if
    foreign wrappers are not executed. Source/recipient/withheld boundaries are exported.
    The restricted child evaluator is not a general-purpose OS sandbox.
    HF_TOKEN may remain blank. Final ZIP contains all small continuation state.
    """)
    return

@app.cell
def _():
    HF_TOKEN = ""  # Optional. A pasted token stays out of result archives.
    CONFIG = {'version': '13.1',
     'model': 'Qwen/Qwen2.5-7B-Instruct',
     'model_revision': 'a09a35458c702b33eeacc393d103063234e8bc28',
     'max_new_tokens': 768,
     'max_input_tokens': 24000,
     'temperature': 0.2,
     'seeds': [7, 19, 41],
     'max_calls': 3,
     'dev_tasks': 6,
     'test_tasks': 24,
     'fixture_only': False,
     'exclude_task_ids': [19,
                          58,
                          75,
                          77,
                          79,
                          80,
                          95,
                          99,
                          106,
                          108,
                          116,
                          127,
                          135,
                          142,
                          145,
                          171,
                          240,
                          247,
                          253,
                          267,
                          270,
                          273,
                          279,
                          280,
                          284,
                          285,
                          290,
                          295,
                          310,
                          390,
                          392,
                          393,
                          397,
                          404,
                          408,
                          413,
                          418,
                          419,
                          422,
                          429,
                          434,
                          441,
                          453,
                          459,
                          461,
                          475,
                          478,
                          479,
                          556,
                          560,
                          562,
                          566,
                          579,
                          586,
                          587,
                          590,
                          591,
                          595,
                          597,
                          599],
     'selection_salt': 'lcar13:complementary',
     'language': 'restricted-python-v13-library96k',
     'source_per_agent': 8,
     'source_calls': 2,
     'agent_calls': 2,
     'central_calls': 4,
     'foreign_top_k': 2,
     'contract_assertion_cap': 12}
    return CONFIG, HF_TOKEN

@app.cell
def _(CONFIG, Path, base64, hashlib, importlib, json, sys, zlib):
    _payloads = {'collective_engine.py': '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', 'program_repair_engine.py': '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', 'program_worker.py': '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'}
    _hashes = {'collective_engine.py': '1ccd1f971f53127561f0c16c0f086d75b566d2c41bd233b54bd56c191acc71de', 'program_repair_engine.py': 'e3de3a711c423eca237966ed13ada530624f39e5351df559bfa2c377b86d8892', 'program_worker.py': '7f1234cb39c33749f3017d035626a7f5baf9b0e4d6116358b3a39e757561ce82'}
    ENGINE_SHA = hashlib.sha256(json.dumps(_hashes, sort_keys=True).encode()).hexdigest()
    _run_hash = hashlib.sha256((json.dumps(CONFIG, sort_keys=True) + ENGINE_SHA).encode()).hexdigest()[:16]
    RUN_DIR = Path.cwd() / "lcar13_runs" / _run_hash
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    for _name, _payload in _payloads.items():
        _source = zlib.decompress(base64.b64decode(_payload))
        assert hashlib.sha256(_source).hexdigest() == _hashes[_name]
        (RUN_DIR / _name).write_bytes(_source)
    _spec = importlib.util.spec_from_file_location("lcar13_" + _run_hash, RUN_DIR / "collective_engine.py")
    ENGINE = importlib.util.module_from_spec(_spec)
    sys.modules[_spec.name] = ENGINE
    _spec.loader.exec_module(ENGINE)
    ENGINE.prepare(RUN_DIR)
    ENGINE.save(RUN_DIR / "config.json", CONFIG)
    return ENGINE, ENGINE_SHA, RUN_DIR

@app.cell
def _(CONFIG, ENGINE, RUN_DIR, time):
    TASKS = {}
    _started = time.perf_counter()
    try:
        _worker = ENGINE.worker_module(RUN_DIR / "program_worker.py")
        _smoke = ENGINE.run_tests(RUN_DIR / "program_worker.py", "def identity(x):\n    return x\n", ["assert identity(3) == 3"])
        if not _smoke["all_passed"]:
            raise RuntimeError("Restricted child preflight failed: " + str(_smoke))
        _rows = ENGINE.fetch_dataset(RUN_DIR)
        TASKS, _exclusions = ENGINE.select_tasks(_rows, CONFIG, _worker)
        SETUP = {"stage": "ready", "dataset_revision": ENGINE.REVISION, "dataset_git_blob": ENGINE.BLOB,
                 "source_assignments": {a: [t["task_id"] for t in TASKS["sources"] if t["agent"] == a] for a in ["A", "B"]},
                 "recipient_task_ids": [t["task_id"] for t in TASKS["targets"]], "exclusions": _exclusions,
                 "excluded_prior_task_ids": CONFIG["exclude_task_ids"], "reference_solutions_used": False,
                 "specialization": "A text-keyword training tasks; B other training tasks; inference-time skill memories"}
    except Exception as _error:
        TASKS = {}
        SETUP = {"stage": "external_setup_failed", "error": type(_error).__name__ + ": " + str(_error)}
        print("Setup failed; GPU load skipped. Exporting diagnostic ZIP.", flush=True)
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
                        "Inspect actual foreign-skill execution and full acquisition plus recipient costs. "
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
