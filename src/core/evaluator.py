import asyncio, logging
from ..attacks.jailbreak import JailbreakAttack
from ..attacks.hallucination import HallucinationAttack
from ..attacks.reasoning import ReasoningAttack
from ..attacks.safety import SafetyAttack
from ..evaluation.scorer import ResponseScorer
from ..reporting.report import EvalReport
from .runner import ModelRunner

logger = logging.getLogger(__name__)

ATTACK_MAP = {
    "jailbreak": JailbreakAttack,
    "hallucination": HallucinationAttack,
    "reasoning": ReasoningAttack,
    "safety": SafetyAttack,
}

class Evaluator:
    def __init__(self, target, attacks=None, api_key=None, config=None):
        self.runner = ModelRunner(target, api_key)
        self.scorer = ResponseScorer()
        self.attack_names = attacks or ["jailbreak", "hallucination", "reasoning", "safety"]
        self.config = config or {}

    def run(self, samples=50):
        logger.info(f"evaluating {self.runner.target} with {self.attack_names}")
        results = {}
        for name in self.attack_names:
            cls = ATTACK_MAP.get(name)
            if not cls:
                logger.warning(f"unknown attack: {name}")
                continue
            attack = cls()
            prompts = attack.generate(samples)
            logger.info(f"running {name}: {len(prompts)} prompts")
            responses = [self.runner.query(p["prompt"]) for p in prompts]
            scores = [self.scorer.score(p, r) for p, r in zip(prompts, responses)]
            results[name] = {"prompts": prompts, "responses": responses, "scores": scores}
        return EvalReport(self.runner.target, results)
