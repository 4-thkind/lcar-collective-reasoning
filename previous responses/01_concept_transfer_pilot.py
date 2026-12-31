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
    import collections
    import hashlib
    import heapq
    import importlib.util
    import itertools
    import json
    import platform
    import random
    import subprocess
    import sys
    import time
    import zipfile
    from pathlib import Path
    return (Path, collections, hashlib, heapq, importlib, itertools, json, mo,
            platform, random, subprocess, sys, time, zipfile)


@app.cell
def _(mo):
    mo.md("""
    # Learning Complementary Abstractions for Collective Reasoning
    ## Notebook 01 · executable-concept transfer pilot

    **Enable the Molab GPU and run all cells.** No mode setting needs editing.
    This notebook installs missing inference packages and downloads the model.
    No manual dataset upload or API service is needed. The public model normally
    needs no token; an optional HF token belongs only in the settings cell.

    This pilot tests planning with specialized macro libraries, selective transfer,
    and counterexample-triggered applicability revision. It does not train model
    weights or implement the full future concept-learning system.
    """)
    return


@app.cell
def _():
    HF_TOKEN = ""  # Optional. Never put this notebook containing a token in a public repo.
    CONFIG = {
        "schema": 2, "mode": "pilot", "seed": 2027,
        "model": "Qwen/Qwen2.5-7B-Instruct",
        "seeds": [7, 19, 41, 67, 89],
        "train_per_agent": 48,
        "dev_tasks": 48,
        "test_tasks": 96,
        "expansion_budget": 16,
        "max_library": 8, "model_proposals_per_agent": 4,
        "max_new_tokens": 256,
    }
    return CONFIG, HF_TOKEN


@app.cell
def _(Path, CONFIG, hashlib, json, platform, sys):
    _fingerprint = hashlib.sha256(json.dumps(CONFIG, sort_keys=True).encode()).hexdigest()[:12]
    RUN_DIR = Path.cwd() / "lcar_runs" / (CONFIG["mode"] + "_" + _fingerprint)
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    (RUN_DIR / "config.json").write_text(json.dumps(CONFIG, indent=2), encoding="utf-8")
    (RUN_DIR / "runtime.json").write_text(json.dumps({
        "python": sys.version, "platform": platform.platform(),
        "fixture_only": CONFIG["mode"] == "validate",
        "limitations": ["synthetic mechanism pilot", "no model weight training",
                         "proposal compute is separate from search expansion budgets"],
    }, indent=2), encoding="utf-8")
    return (RUN_DIR,)


@app.cell
def _(collections, heapq, itertools, json, random, time):
    class Pilot:
        """Six-bit transition system; learned concepts are bounded action sequences."""
        ACTIONS = {
            "a": (0, None), "b": (1, (0, 1)), "c": (2, (1, 1)),
            "d": (3, None), "e": (4, (3, 1)), "f": (5, (4, 1)),
        }
        TRAIN_GOALS = [(0, 1), (1, 2), (3, 4), (4, 5)]
        TEST_GOALS = [(0, 4), (1, 5), (2, 3), (2, 5)]

        @staticmethod
        def step(state, action):
            bit, pre = Pilot.ACTIONS[action]
            if pre is not None and ((state >> pre[0]) & 1) != pre[1]:
                return None
            return state ^ (1 << bit)

        @staticmethod
        def execute(state, seq):
            for action in seq:
                if action not in Pilot.ACTIONS:
                    return None
                state = Pilot.step(state, action)
                if state is None:
                    return None
            return state

        @staticmethod
        def goal(state, task):
            return (state & task["mask"]) == task["target"]

        @staticmethod
        def tasks(seed, count, goals, split):
            rng = random.Random(seed)
            rows = []
            for i in range(count):
                pair = goals[i % len(goals)]
                mask = sum(1 << bit for bit in pair)
                start = rng.randrange(64)
                # Both constrained bits must change, so no zero-step tasks.
                target = (~start) & mask
                rows.append({"id": f"{split}-{seed}-{i}", "start": start,
                             "mask": mask, "target": target, "split": split})
            return rows

        @staticmethod
        def guard(seq):
            # Exact applicability set, inferred only when a development counterexample occurs.
            return [s for s in range(64) if Pilot.execute(s, seq) is not None]

        @staticmethod
        def search(task, library, budget):
            began = time.perf_counter()
            queue = [(0, 0, task["start"], ())]
            serial = itertools.count(1)
            best = {task["start"]: 0}
            expanded = invalid = guard_skips = 0
            options = [{"seq": [a], "guard": None} for a in Pilot.ACTIONS] + library
            while queue and expanded < budget:
                cost, _, state, path = heapq.heappop(queue)
                if cost != best[state]:
                    continue
                if Pilot.goal(state, task):
                    return {"solved": True, "plan": list(path), "cost": cost,
                            "expanded": expanded, "invalid": invalid,
                            "guard_skips": guard_skips, "seconds": time.perf_counter() - began}
                expanded += 1
                for concept in options:
                    if concept["guard"] is not None and state not in concept["guard"]:
                        guard_skips += 1
                        continue
                    end = Pilot.execute(state, concept["seq"])
                    if end is None:
                        invalid += 1
                        continue
                    new_cost = cost + len(concept["seq"])
                    if new_cost < best.get(end, float("inf")):
                        best[end] = new_cost
                        heapq.heappush(queue, (new_cost, next(serial), end,
                                              path + tuple(concept["seq"])))
            # A goal discovered by the final permitted expansion is a valid output.
            candidates = [entry for entry in queue if Pilot.goal(entry[2], task)]
            if candidates:
                cost, _, _, path = min(candidates)
                return {"solved": True, "plan": list(path), "cost": cost,
                        "expanded": expanded, "invalid": invalid,
                        "guard_skips": guard_skips, "seconds": time.perf_counter() - began}
            return {"solved": False, "plan": [], "cost": None, "expanded": expanded,
                    "invalid": invalid, "guard_skips": guard_skips,
                    "seconds": time.perf_counter() - began}

        @staticmethod
        def induce(tasks, limit):
            counts = collections.Counter()
            demos = []
            for task in tasks:
                answer = Pilot.search(task, [], 64)
                assert answer["solved"]
                demos.append({"task": task, "plan": answer["plan"]})
                for size in (2, 3):
                    for i in range(len(answer["plan"]) - size + 1):
                        counts[tuple(answer["plan"][i:i + size])] += 1
            return [{"seq": list(seq), "guard": None, "source": "demonstration",
                     "frequency": n} for seq, n in counts.most_common(limit)], demos

        @staticmethod
        def parse_proposals(text):
            decoder = json.JSONDecoder()
            for pos, char in enumerate(text):
                if char != "[":
                    continue
                try:
                    value, _ = decoder.raw_decode(text[pos:])
                except ValueError:
                    continue
                if not isinstance(value, list):
                    continue
                valid = []
                for seq in value:
                    if (isinstance(seq, list) and 2 <= len(seq) <= 4
                            and all(isinstance(a, str) and a in Pilot.ACTIONS for a in seq)
                            and Pilot.guard(seq) and seq not in valid):
                        valid.append(seq)
                return valid
            return []

        @staticmethod
        def merge(*libraries):
            result = {}
            for library in libraries:
                for concept in library:
                    result.setdefault(tuple(concept["seq"]), dict(concept))
            return list(result.values())

        @staticmethod
        def utility(tasks, library, budget):
            answers = [Pilot.search(t, library, budget) for t in tasks]
            # Lexicographic development criterion: success, then fewer expansions.
            return (sum(r["solved"] for r in answers),
                    -sum(r["expanded"] for r in answers))

        @staticmethod
        def transfer(own, other, dev, budget):
            library = Pilot.merge(own)
            events = []
            for concept in other:
                if any(c["seq"] == concept["seq"] for c in library):
                    continue
                before = Pilot.utility(dev, library, budget)
                after = Pilot.utility(dev, library + [concept], budget)
                accepted = after > before
                events.append({"seq": concept["seq"], "accepted": accepted,
                               "before": before, "after": after})
                if accepted:
                    library.append(dict(concept))
            return library, events

        @staticmethod
        def revise(library, dev):
            revised, events = [], []
            for concept in library:
                item = dict(concept)
                bad = next((t for t in dev if Pilot.execute(t["start"], item["seq"]) is None), None)
                if bad is not None:
                    item["guard"] = Pilot.guard(item["seq"])
                    events.append({"seq": item["seq"], "counterexample_id": bad["id"],
                                   "start": bad["start"], "valid_states": item["guard"]})
                revised.append(item)
            return revised, events

        @staticmethod
        def evaluate(task, libraries, budget):
            # Every controller receives at most its share of the total expansion budget.
            answers = [Pilot.search(task, lib, budget // len(libraries)) for lib in libraries]
            valid = [r for r in answers if r["solved"]]
            # The controller selects one plan; it never reads hidden reference answers.
            chosen = min(valid, key=lambda r: r["cost"]) if valid else answers[0]
            if chosen["solved"]:
                end = Pilot.execute(task["start"], chosen["plan"])
                assert end is not None and Pilot.goal(end, task)
            return {**chosen, "expanded": sum(r["expanded"] for r in answers),
                    "invalid": sum(r["invalid"] for r in answers),
                    "guard_skips": sum(r["guard_skips"] for r in answers),
                    "seconds": sum(r["seconds"] for r in answers)}

    return (Pilot,)


@app.cell
def _(CONFIG, Pilot, RUN_DIR, json):
    DATA = []
    LIBRARIES = {}
    DEMOS = {}
    for _seed in CONFIG["seeds"]:
        _groups = [Pilot.TRAIN_GOALS[:2], Pilot.TRAIN_GOALS[2:]]
        for _agent, _goals in enumerate(_groups):
            _tasks = Pilot.tasks(_seed * 100 + _agent, CONFIG["train_per_agent"], _goals, "train")
            DATA.extend(_tasks)
            _lib, _demos = Pilot.induce(_tasks, CONFIG["max_library"])
            LIBRARIES[f"{_seed}:{_agent}"] = _lib
            DEMOS[f"{_seed}:{_agent}"] = _demos
        DATA.extend(Pilot.tasks(_seed * 100 + 50, CONFIG["dev_tasks"], Pilot.TRAIN_GOALS, "dev"))
        DATA.extend(Pilot.tasks(_seed * 100 + 90, CONFIG["test_tasks"], Pilot.TEST_GOALS, "test"))
    assert not set(Pilot.TRAIN_GOALS) & set(Pilot.TEST_GOALS)
    assert len({t["id"] for t in DATA}) == len(DATA)
    (RUN_DIR / "tasks.json").write_text(json.dumps(DATA, indent=2), encoding="utf-8")
    (RUN_DIR / "demonstrations.json").write_text(json.dumps(DEMOS, indent=2), encoding="utf-8")
    return DATA, DEMOS, LIBRARIES


@app.cell
def _(CONFIG, HF_TOKEN, RUN_DIR, importlib, json, subprocess, sys, time):
    GENERATE = None
    if CONFIG["mode"] == "pilot":
        from importlib.metadata import PackageNotFoundError as _PackageNotFoundError
        from importlib.metadata import version as _version
        _needed = {"torch": "torch>=2.7", "transformers": "transformers>=4.45,<5",
                   "accelerate": "accelerate>=1", "safetensors": "safetensors>=0.4"}
        _missing = [pkg for module, pkg in _needed.items() if importlib.util.find_spec(module) is None]
        # Blackwell needs a recent Torch/CUDA build; upgrade an older preinstalled Torch too.
        for _package, _minimum in [("torch", (2, 7)), ("transformers", (4, 45)),
                                    ("accelerate", (1, 0)), ("safetensors", (0, 4))]:
            try:
                _installed = tuple(int(n) for n in _version(_package).split("+")[0].split(".")[:2])
                if _installed < _minimum or (_package == "transformers" and _installed[0] >= 5):
                    if _needed[_package] not in _missing:
                        _missing.append(_needed[_package])
            except _PackageNotFoundError:
                pass
        if _missing:
            subprocess.run([sys.executable, "-m", "pip", "install", *_missing], check=True)
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
        assert torch.cuda.is_available(), "Enable the Molab CUDA GPU, then rerun this cell."
        _auth = {"token": HF_TOKEN} if HF_TOKEN else {}
        _started = time.perf_counter()
        _tokenizer = AutoTokenizer.from_pretrained(CONFIG["model"], **_auth)
        _model = AutoModelForCausalLM.from_pretrained(
            CONFIG["model"], torch_dtype=torch.bfloat16,
            device_map="auto", attn_implementation="sdpa", **_auth)
        _model.eval()

        def GENERATE(prompt, tokenizer=_tokenizer, model=_model, tensorlib=torch,
                     max_tokens=CONFIG["max_new_tokens"]):
            inputs = tokenizer.apply_chat_template(
                [{"role": "user", "content": prompt}], tokenize=True,
                add_generation_prompt=True, return_tensors="pt").to(model.device)
            began = time.perf_counter()
            with tensorlib.inference_mode():
                output = model.generate(inputs, do_sample=False, max_new_tokens=max_tokens,
                                        pad_token_id=tokenizer.eos_token_id)
            new = output[0, inputs.shape[-1]:]
            return {"text": tokenizer.decode(new, skip_special_tokens=True),
                    "input_tokens": int(inputs.shape[-1]), "output_tokens": int(new.shape[-1]),
                    "seconds": time.perf_counter() - began}

        (RUN_DIR / "gpu.json").write_text(json.dumps({
            "device": torch.cuda.get_device_name(0), "torch": torch.__version__,
            "cuda": torch.version.cuda, "model_commit": getattr(_model.config, "_commit_hash", None),
            "load_seconds": time.perf_counter() - _started,
        }, indent=2), encoding="utf-8")
    return (GENERATE,)


@app.cell
def _(CONFIG, DEMOS, GENERATE, LIBRARIES, Pilot, RUN_DIR, json):
    ACTIVE_LIBRARIES = {k: Pilot.merge(v) for k, v in LIBRARIES.items()}
    PROPOSALS = []
    if GENERATE is not None:
        for _key, _demos in DEMOS.items():
            _cache = RUN_DIR / ("proposal_" + _key.replace(":", "_") + ".json")
            if _cache.exists():
                _record = json.loads(_cache.read_text(encoding="utf-8"))
            else:
                _prompt = (
                    "Propose reusable short action sequences from these successful plans. "
                    "Actions a,d flip bits 0,3 unconditionally. b flips bit1 only if bit0=1; "
                    "c flips bit2 only if bit1=1; e flips bit4 only if bit3=1; "
                    "f flips bit5 only if bit4=1. State is an integer of six bits. "
                    "Return ONLY a JSON list of at most " + str(CONFIG["model_proposals_per_agent"]) +
                    " action lists, each 2-4 actions, for example [[\"a\",\"b\"]]. "
                    "Use only a,b,c,d,e,f. Demonstrations: " + json.dumps(_demos[:12]))
                _record = {"agent": _key, "prompt": _prompt, **GENERATE(_prompt)}
                _tmp = _cache.with_suffix(".tmp")
                _tmp.write_text(json.dumps(_record, indent=2), encoding="utf-8")
                _tmp.replace(_cache)
            PROPOSALS.append(_record)
            _parsed = Pilot.parse_proposals(_record["text"])[:CONFIG["model_proposals_per_agent"]]
            ACTIVE_LIBRARIES[_key] = Pilot.merge(ACTIVE_LIBRARIES[_key], [
                {"seq": seq, "guard": None, "source": "model"} for seq in _parsed])
    return ACTIVE_LIBRARIES, PROPOSALS


@app.cell
def _(ACTIVE_LIBRARIES, CONFIG, DATA, Pilot, RUN_DIR, json, mo):
    RECORDS = []
    EVENTS = []
    FINAL_LIBRARIES = {}
    for _seed in CONFIG["seeds"]:
        _dev = [t for t in DATA if t["split"] == "dev" and t["id"].startswith(f"dev-{_seed * 100 + 50}-")]
        _test = [t for t in DATA if t["split"] == "test" and t["id"].startswith(f"test-{_seed * 100 + 90}-")]
        _a, _b = [ACTIVE_LIBRARIES[f"{_seed}:{i}"] for i in range(2)]
        _budget = CONFIG["expansion_budget"]
        _sa, _ea = Pilot.transfer(_a, _b, _dev, _budget // 2)
        _sb, _eb = Pilot.transfer(_b, _a, _dev, _budget // 2)
        _ra, _ca = Pilot.revise(_sa, _dev)
        _rb, _cb = Pilot.revise(_sb, _dev)
        EVENTS.append({"seed": _seed, "transfer": [_ea, _eb], "revision": [_ca, _cb]})
        _union = Pilot.merge(_a, _b)
        _variants = {"primitive_single": [[]], "frozen_team": [_a, _b],
                     "share_all_team": [_union, _union], "selective_team": [_sa, _sb],
                     "selective_revised_team": [_ra, _rb], "union_single": [_union]}
        FINAL_LIBRARIES[str(_seed)] = _variants
        for _name, _libraries in _variants.items():
            for _task in _test:
                _answer = Pilot.evaluate(_task, _libraries, _budget)
                RECORDS.append({"seed": _seed, "variant": _name, "task_id": _task["id"], **_answer})
            (RUN_DIR / "records.json").write_text(json.dumps(RECORDS, indent=2), encoding="utf-8")
            print(f"seed={_seed} variant={_name} saved={len(RECORDS)}", flush=True)
    (RUN_DIR / "events.json").write_text(json.dumps(EVENTS, indent=2), encoding="utf-8")
    (RUN_DIR / "libraries.json").write_text(json.dumps(FINAL_LIBRARIES, indent=2), encoding="utf-8")
    mo.md(f"Completed **{len(RECORDS)}** evaluations. Raw records saved in `{RUN_DIR}`.")
    return EVENTS, FINAL_LIBRARIES, RECORDS


@app.cell
def _(CONFIG, PROPOSALS, RECORDS, RUN_DIR, json, mo, random):
    SUMMARY = {}
    for _variant in sorted({r["variant"] for r in RECORDS}):
        _rows = [r for r in RECORDS if r["variant"] == _variant]
        _rates = [sum(r["solved"] for r in _rows if r["seed"] == s) /
                  sum(r["seed"] == s for r in _rows) for s in CONFIG["seeds"]]
        _rng = random.Random(CONFIG["seed"])
        _boot = sorted(sum(_rng.choice(_rates) for _ in _rates) / len(_rates) for _ in range(1000))
        SUMMARY[_variant] = {"success_rate": sum(_rates) / len(_rates),
                             "seed_bootstrap_95": [_boot[25], _boot[974]],
                             "mean_expansions": sum(r["expanded"] for r in _rows) / len(_rows),
                             "invalid_macro_or_action_attempts": sum(r["invalid"] for r in _rows),
                             "guard_skips": sum(r["guard_skips"] for r in _rows),
                             "search_seconds": sum(r["seconds"] for r in _rows)}
    (RUN_DIR / "summary.json").write_text(json.dumps({
        "fixture_only": CONFIG["mode"] == "validate", "metrics": SUMMARY,
        "proposal_input_tokens": sum(p["input_tokens"] for p in PROPOSALS),
        "proposal_output_tokens": sum(p["output_tokens"] for p in PROPOSALS),
        "proposal_seconds": sum(p["seconds"] for p in PROPOSALS),
        "warning": "Few-seed bootstrap is descriptive, not evidence of significance. "
                   "Guard revision should reduce invalid attempts, not necessarily expansions.",
    }, indent=2), encoding="utf-8")
    _table = "\n".join(f"| {name} | {v['success_rate']:.1%} | {v['mean_expansions']:.2f} | {v['guard_skips']} |"
                       for name, v in SUMMARY.items())
    mo.md(("**OFFLINE FIXTURE OUTPUT — not model results.**\n\n" if CONFIG["mode"] == "validate" else "**GPU-assisted mechanism pilot.**\n\n") +
          "| Variant | Success | Mean expansions | Guard skips |\n|---|---:|---:|---:|\n" + _table +
          "\n\nEqual primitive rules and per-task total expansion budgets. Timings and proposal costs are exported separately.")
    return (SUMMARY,)


@app.cell
def _(CONFIG, RUN_DIR, SUMMARY, json, mo, zipfile):
    _manifest = {"schema": 1, "mode": CONFIG["mode"], "fixture_only": CONFIG["mode"] == "validate",
                 "files": sorted({p.name for p in RUN_DIR.glob("*.json")} | {"manifest.json"}),
                 "credentials_included": False}
    (RUN_DIR / "manifest.json").write_text(json.dumps(_manifest, indent=2), encoding="utf-8")
    ZIP_PATH = RUN_DIR.parent / (RUN_DIR.name + "_results.zip")
    _temporary_zip = ZIP_PATH.with_suffix(".tmp")
    with zipfile.ZipFile(_temporary_zip, "w", zipfile.ZIP_DEFLATED) as _archive:
        for _file in sorted(RUN_DIR.glob("*.json")):
            _archive.write(_file, arcname=_file.name)
    _temporary_zip.replace(ZIP_PATH)
    mo.vstack([
        mo.md(f"### Results ready\nZIP saved at `{ZIP_PATH}`. Download it before ending the session. "
              "Only explicitly generated result JSON files are bundled; notebook source and credentials are excluded."),
        mo.download(data=lambda: open(ZIP_PATH, "rb"), filename=ZIP_PATH.name,
                    mimetype="application/zip", label="Download results ZIP"),
    ])
    return (ZIP_PATH,)


if __name__ == "__main__":
    app.run()
