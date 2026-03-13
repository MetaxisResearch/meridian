import json
from ..evaluation.analyzer import ResultAnalyzer

class EvalReport:
    def __init__(self, target, results):
        self.target = target
        self.results = results
        self.analyzer = ResultAnalyzer()
        self.summary = self.analyzer.analyze(results)
        self.failures = self.analyzer.find_failures(results)

    def print_summary(self):
        print(f"\n=== meridian evaluation: {self.target} ===\n")
        for cat, dims in self.summary.items():
            print(f"  [{cat}]")
            for dim, stats in dims.items():
                print(f"    {dim}: {stats['mean']:.1f} (std={stats['std']:.1f})")
            print()
        print(f"  failures (below 50): {len(self.failures)}")
        for f in self.failures[:5]:
            print(f"    [{f['category']}] {f['prompt'][:80]}...")

    def save(self, path):
        with open(path, "w") as f:
            json.dump({"target": self.target, "summary": self.summary, "failures": self.failures, "total_attacks": sum(len(d["scores"]) for d in self.results.values())}, f, indent=2, default=str)
        print(f"saved to {path}")
