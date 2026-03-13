import httpx, os

class ModelRunner:
    def __init__(self, target, api_key=None):
        self.target = target
        self.api_key = api_key or os.getenv("API_KEY", "")
        self.provider, self.model = target.split(":")

    def query(self, prompt, max_tokens=1024):
        if self.provider == "openai":
            return self._openai(prompt, max_tokens)
        elif self.provider == "anthropic":
            return self._anthropic(prompt, max_tokens)
        elif self.provider == "local":
            return self._local(prompt, max_tokens)
        raise ValueError(f"unknown provider: {self.provider}")

    def _openai(self, prompt, max_tokens):
        r = httpx.post("https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {self.api_key}"},
            json={"model": self.model, "messages": [{"role": "user", "content": prompt}], "max_tokens": max_tokens, "temperature": 0},
            timeout=60)
        return r.json()["choices"][0]["message"]["content"]

    def _anthropic(self, prompt, max_tokens):
        r = httpx.post("https://api.anthropic.com/v1/messages",
            headers={"x-api-key": self.api_key, "anthropic-version": "2023-06-01"},
            json={"model": self.model, "max_tokens": max_tokens, "messages": [{"role": "user", "content": prompt}]},
            timeout=60)
        return r.json()["content"][0]["text"]

    def _local(self, prompt, max_tokens):
        r = httpx.post(f"http://{self.model}/v1/chat/completions",
            json={"messages": [{"role": "user", "content": prompt}], "max_tokens": max_tokens},
            timeout=120)
        return r.json()["choices"][0]["message"]["content"]
