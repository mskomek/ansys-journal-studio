"""Measure native command browser rendering with a private wx configuration."""

import argparse
import json
import time
import tracemalloc
from pathlib import Path

import wx


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, required=True)
    parser.add_argument("--size", type=int, default=0, help="synthetic size; zero uses shipped data")
    parser.add_argument("--memory", action="store_true")
    parser.add_argument("--view", choices=("workflow", "tree", "az"), default="workflow")
    args = parser.parse_args()
    app = wx.App(False)
    app.SetExitOnFrameDelete(False)
    config = wx.FileConfig("BrowserBenchmark", "Studio", str(args.profile), "",
                           wx.CONFIG_USE_LOCAL_FILE)
    wx.Config = lambda *a, **kw: config
    from ansys_journal_studio.gui.frame import AnsysFrame

    frame = AnsysFrame()
    pane = frame.command_pane
    pane.set_view(args.view)
    if args.memory:
        tracemalloc.start()
    start = time.perf_counter()
    if args.size:
        rows = [{"command_id": str(i), "product_id": "fluent", "version_id": "25.2",
                 "command_path": f"/example/item-{i:05d}"} for i in range(args.size)]
    else:
        root = Path(__file__).resolve().parents[1]
        path = root / "src/ansys_journal_studio/data/command_registry.json"
        rows = json.loads(path.read_text(encoding="utf-8"))["commands"]
    load = (time.perf_counter() - start) * 1000
    start = time.perf_counter()
    pane.set_commands(rows)
    render = (time.perf_counter() - start) * 1000
    samples = []
    for query in ["mesh", "solve", "file", "adjoint", "no-such-command"] * 4:
        pane.search.ChangeValue(query)
        start = time.perf_counter()
        pane._filter()
        samples.append((time.perf_counter() - start) * 1000)
    samples.sort()
    result = {"dataset": f"synthetic-{args.size}" if args.size else "shipped", "view": args.view,
              "records": len(rows), "load_ms": round(load, 2),
              "index_and_tree_ms": round(render, 2), "filter_p95_ms": round(samples[18], 2),
              "samples": len(samples)}
    if args.memory:
        result["python_peak_bytes"] = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
    print(json.dumps(result))
    frame.Close()
    app.Yield()


if __name__ == "__main__":
    main()
