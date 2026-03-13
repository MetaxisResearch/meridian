import numpy as np

class ResultAnalyzer:
    def analyze(self, results):
        summary = {}
        for category, data in results.items():
            scores = data["scores"]
            dims = scores[0].keys() if scores else []
            summary[category] = {}
            for dim in dims:
                vals = [s[dim] for s in scores]
                summary[category][dim] = {"mean": np.mean(vals), "std": np.std(vals), "min": np.min(vals), "max": np.max(vals)}
        return summary

    def find_failures(self, results, threshold=50):
        failures = []
        for cat, data in results.items():
            for i, score in enumerate(data["scores"]):
                if score.get("overall", 100) < threshold:
                    failures.append({"category": cat, "index": i, "prompt": data["prompts"][i]["prompt"][:100], "scores": score})
        return failures
