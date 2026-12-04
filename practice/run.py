"""
Run the practice problems: one file per template, grouped by topic and priority.

    practice/
      01_arrays_hashing/
        1_must_know/      01_two_sum.py, 02_top_k_frequent.py, …   🔴 asked often: must be automatic
        2_important/      01_longest_consecutive.py, …             🟡 common: solve once
        3_rarely_asked/   …                                        🟢 rare: hidden unless --all
      02_two_pointers/ …

GUIDELINE: master the popular, fundamental templates; don't spend time on what's rarely asked.

7-DAY BRUSH-UP PLAN (do 🔴 first, then 🟡 if time)
  Day 1  Arrays & Hashing, Two Pointers, Sliding Window      python practice/run.py --day 1
  Day 2  Binary Search, Linked List (incl. LRU), Stack       python practice/run.py --day 2
  Day 3  Trees (DFS), BFS                                    python practice/run.py --day 3
  Day 4  Graphs, Heap, Intervals                             python practice/run.py --day 4
  Day 5  Backtracking, Dynamic Programming                   python practice/run.py --day 5
  Day 6  Prefix Sum, Greedy, Trie, Matrices, Bits            python practice/run.py --day 6
  Day 7  Reset (git checkout practice/), redo every 🔴, timed python practice/run.py --must

HOW TO USE
  1. Open a problem file and replace `raise NotImplementedError` with your solution.
  2. Run its tests:
       python practice/05_linked_list/1_must_know/04_lru_cache.py   # one file
       python practice/run.py lru two_sum                          # by name or topic
       python practice/run.py --day 2 | --must | --all              # by plan day / 🔴 only / include 🟢
  3. Reset to blank stubs to practice again:  git checkout practice/

Status: ✅ pass · ❌ fail (shows the failing case) · ⬜ not started · 💥 crashed
Time box: 🔴 15 min, 🟡 25 min. If stuck, read the template in dsa-templates.md, then retry from blank.
"""
import importlib.util
import pathlib
import sys
import traceback

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from common import TOPICS  # noqa: E402

PRIORITY_BY_DIR = {"1_must_know": "🔴", "2_important": "🟡", "3_rarely_asked": "🟢"}
PRIORITY_LABEL = {"🔴": "🔴 Must know", "🟡": "🟡 Important", "🟢": "🟢 Rarely asked"}


def load(path):
    """Import one problem file as a module."""
    path = pathlib.Path(path).resolve()
    spec = importlib.util.spec_from_file_location(f"practice_{path.parent.parent.name}_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def discover():
    """Every problem file, as (topic number, priority, path), ordered by topic, priority, file name."""
    problems = []
    for path in sorted(ROOT.glob("[0-9][0-9]_*/[0-9]_*/[0-9][0-9]_*.py")):
        topic = int(path.parent.parent.name[:2])
        problems.append((topic, PRIORITY_BY_DIR[path.parent.name], path))
    return problems


def check(module):
    """Run a module's tests → (status, detail)."""
    entry = module.ENTRY
    try:
        getattr(module, "test_" + entry)(getattr(module, entry))
        return "✅", ""
    except NotImplementedError:
        return "⬜", ""
    except AssertionError as e:
        return "❌", str(e)
    except Exception as e:
        frame = traceback.extract_tb(e.__traceback__)[-1]
        return "💥", f"{type(e).__name__}: {e} ({pathlib.Path(frame.filename).name}, line {frame.lineno})"


def run_file(path):
    """Used by `python <problem file>`: test just that file."""
    status, detail = check(sys.modules["__main__"])
    print(f"{status} {pathlib.Path(path).stem}")
    if detail:
        print(f"   {detail}")


def main(argv, modules=None):
    day = None
    if "--day" in argv:
        i = argv.index("--day")
        day = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    must = "--must" in argv
    show_all = "--all" in argv
    filters = [a.lower() for a in argv if not a.startswith("--")]

    by_priority = {p: [0, 0] for p in PRIORITY_LABEL}            # priority → [passed, total]
    hidden, current = 0, (None, None)
    for topic, priority, path in discover():
        topic_name, topic_day = TOPICS[topic]
        if must and priority != "🔴":
            continue
        if day is not None and day != 7 and topic_day != day:
            continue
        if day == 7 and priority != "🔴":
            continue
        if filters and not any(f in path.stem.lower() or f in topic_name.lower() for f in filters):
            continue
        if priority == "🟢" and not show_all and not filters:
            hidden += 1
            continue

        module = (modules or {}).get(path) or load(path)
        if topic != current[0]:
            print(f"\n{topic}. {topic_name} (Day {topic_day})")
        if (topic, priority) != current:
            print(f"  {PRIORITY_LABEL[priority]}")
        current = (topic, priority)

        status, detail = check(module)
        by_priority[priority][1] += 1
        by_priority[priority][0] += status == "✅"
        print(f"    {status} {path.stem:<34} {module.TEMPLATE}")
        if detail:
            print(f"          {detail[:300]}")

    parts = [f"{p} {done}/{total}" for p, (done, total) in by_priority.items() if total]
    if hidden:
        parts.append(f"{hidden} 🟢 hidden (--all to show)")
    print("\nPassed: " + " · ".join(parts) if parts else "\nNo problems match.")


if __name__ == "__main__":
    main(sys.argv[1:])
