import json, os

class DatasetLoader:
    def __init__(self, data_dir="datasets"):
        self.data_dir = data_dir

    def load(self, name):
        path = os.path.join(self.data_dir, f"{name}.json")
        if not os.path.exists(path):
            raise FileNotFoundError(f"dataset not found: {path}")
        with open(path) as f:
            return json.load(f)

    def list_available(self):
        if not os.path.exists(self.data_dir): return []
        return [f.replace(".json", "") for f in os.listdir(self.data_dir) if f.endswith(".json")]
