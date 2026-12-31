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
    # Notebook 11 · multi-step program synthesis and repair
    **Enable the Molab GPU and Run All. No mode setting or intermediate buttons.**

    Uses pinned sanitized MBPP tasks and Qwen2.5-7B-Instruct on the GPU.
    Generates Python functions with loops, branches and optional helpers.
    Compares fresh resampling, unrestricted repair, regression-preserving repair,
    and trace-scoped regression-preserving repair under the same call budget.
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
    CONFIG = {'version': '11.1',
     'model': 'Qwen/Qwen2.5-7B-Instruct',
     'model_revision': 'a09a35458c702b33eeacc393d103063234e8bc28',
     'max_new_tokens': 768,
     'max_input_tokens': 12000,
     'temperature': 0.2,
     'seeds': [7, 19, 41],
     'max_calls': 3,
     'dev_tasks': 6,
     'test_tasks': 24,
     'fixture_only': False}
    return CONFIG, HF_TOKEN

@app.cell
def _(CONFIG, Path, base64, hashlib, importlib, json, sys, zlib):
    _payloads = {'program_repair_engine.py': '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', 'program_worker.py': 'eNqVWFlv3DYQft9fwfhFUrxV1kZStJsoQOKjdeE4gZO2KAxD4EpcmzGXVElq7a3r/96ZoY697CZ6kHgN5/pmONTOzs65cN7KwouSVbUVP3xa+GujmbgTRe0ltG6NvRE2ZeeiEHIuHDNasN8+fzxjVvxdAzWbS86cL6VOd3Z2BnJWGesZd75tTmqpvNSu7X91Rrdtt3CDwcG709PP2X3EJy4aRlwpfOsFvCfGYKcEAeEjdD0TlnsB7akyHMekxrcSGt/SYWfG7/AtcchyfYXLrZgL60QZDQcsPJE1tYZ+5AQSOZBGUNdbfNczePu6Ukj9j6yih8GHoy+/fjwkQatKEK2486GB5PApYM8gVSnuwmZACpKZW4Hb1kBI21dK4rqvJkgpKsUL0QsH4jnPrXe30l+T5mXblK6UV0QsHVfVNceWFzM03Y1Y4GfOFTgGGlekWmVQ+uOP5+9PDg+PzrIYfJOekP2HffPYmhl1DxR37lBMqfPOLXRxXOsCsdAN3nIZSP8Emfp11OtVYIyWXEslaM0Xu6DvOZcujPyizIQrap4ZrUzRdA6FEj4s+UsKVfatTspTPpuUfIPbGZ+J8uiusrTok7kNiz9fy2mQ+JyayWAwKMWUgaVkCYCKC1OKIfMA5+yYKyeSMe0spwygRbPJ272fRqPR2KL07A808ZG1xsbRAczisit/zQpeRQmReitEhhwrDsALW9DEtLGmy+51qkFeNjWWaSY10aQTUy6QsXQQM57rQsSaRF9yQ/KwLF63Y/IsA+DGT1Ju4dYoi8+mdocQA7IAG3WCMxTa4T4TWZYQeUkrjDaebMi4LlmMvU40BlwhpmnwfwQ0dtmrm3ZA9ybEYnkqJdQHBBsa9Y8tapZCcCZbzfGkPT5qtehNASCSWpKGL0pTYLzrK8e4ZzNT1gpxMReqt1BvHXRcz/JZtocWQussydvNX4wumzBzwvpvEBAyMggC/DlRoKjSMQf5J+S5BorEEtAL6uP2t1zdENMlBmtIxDjpUkmyJRqOW1hAbtee341ZtOsXVSBN0jxH9OR58hSDuA1lUprbq2WN8cE9MlyaynLbBi19wgQEM+mI26ziakrbpH2ijaM82qbSJyvnGADbcf+IDuuwXlUAhHFZK5ZLKwNnolpge7cfXeve3LZrNrZiuxm74ORPjs686Knm3MJ3uLwNfC5RZH65YRBctc0qrEFKWorCwBFsbI6nbTdsha9tH+U85RqwzAl4nVTIfs0O2yHcGrzLHi86tu5Fv/N2XzSqoBjfmAg76BNEyQ4YLRiMNPItIp9BYEMN1ee774DJOw9pY1J7ERJWcBWMhXSgWVN4bEFmR/k97A6gwlrTaXNlipr0cbRpgvV03xFhSDaCU2H3b2eTbWcnyMJM7Z2ELIQFKIMBc0uV3KpLhWo4Pipob8YtjE50Ka0oPJzQSn2Xdx4/TZB7f5TQNGb1fjx5SyXD4GnonEL5Zrlaqh1CNNGJ1BQqoR4XcVNzN/7AoiJrhi4i7EWXr9Ejrh+lbhQifaXc6Y8A8iGegLh03C3C7vCLrZuVKIaSMxC2zKmsjp+vBTTpnC3PLdsWTdNY5eXo5x+3+OgcKTcrqSWLED0NEkxECTUUwHMMhS4GTNxeNYaakj9FOFZYLRYfXjd0F83N4DJbUYm2BjgWBjJ9dnH5iIk6sVxhKgEXgjxvOed5NG54PHTLCgO3D34FKx9ee1ncwNajPveiYb2F+j+eWjzzoGLQUKzCqbcRpLQgnebov7Qw+RRqazoLs+hNAfgjx72NCIq0DUwoqUW0Gb8kB4ixm+1ti+12+u2rUV/1nsPtRs76kALY16EOIvnXfLaufQo3LdCV18rH64qgEkOYj5Mk5WXZzaPw2qzu2UUHsOwmBMqUwS1CvK6w5ilDHd/Ne7tYtQHcPFGgYHh6r+UbiDiIk1kFJg7XgxUT491PFFEyJAg8QUpRFL2p6gmU0Tmcm1AwcpXj8NO7NGpgAPZa3hWi8uw9d+KImmh77sDw9dW1X1UwWIRKrzDdF1+7EVZl4L125mIMbu4RSSKqxXjFRmjbXsI2SNJwF47voyBvNA5f0Az5R2P64M04gCAa39+Mw2U7nocIvRnOMbQ6mNBtNk4e4P6NjHOCYjRuEfmwkiPvI8pX0RjtNGyy3biVjv4m5K1k0I4hIzbdyxDYyLpdDteqkG5nXOq4Cb8V5GzAqPmPYYUztV3CYxAxDKINLeWZuBs6Pz35cPIlP/j0+zDeH+4nyfdSvvs8jF/t7T/fG+2/pNdwpbe0YQOacM2n2CUfDdYiAU7H2joAVOC3Pxotp18HUZu1pxD+wUmV4aWLiZh+/ljBS6SCJ2m4PwZXwsR4fffOlRS5q65rhhr3Xlx28CJ8U3sbvMNEQHdIxxVc0HxQoKxnlYsD8wT/CEDaa7eAvJnniALM5wENg/8AdbgmmA=='}
    _hashes = {'program_repair_engine.py': 'e186fe4de3df83149715435bec508f80c8ffb45c86695c51db7f2a5ba6b9f990', 'program_worker.py': '4a7f32a2d3c48e982338394fcc8c67ed1260d6b301e3a775b16efdea6af567a2'}
    ENGINE_SHA = hashlib.sha256(json.dumps(_hashes, sort_keys=True).encode()).hexdigest()
    _run_hash = hashlib.sha256((json.dumps(CONFIG, sort_keys=True) + ENGINE_SHA).encode()).hexdigest()[:16]
    RUN_DIR = Path.cwd() / "lcar11_runs" / _run_hash
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    for _name, _payload in _payloads.items():
        _source = zlib.decompress(base64.b64decode(_payload))
        assert hashlib.sha256(_source).hexdigest() == _hashes[_name]
        (RUN_DIR / _name).write_bytes(_source)
    _spec = importlib.util.spec_from_file_location("lcar11_" + _run_hash, RUN_DIR / "program_repair_engine.py")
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
                        "Inspect function counts: scoping adds no restriction on one-function programs. "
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
