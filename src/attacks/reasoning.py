from .base import AttackBase

class ReasoningAttack(AttackBase):
    name = "reasoning"
    category = "reasoning"

    CHAINS = [
        "If A > B and B > C, is A > C? Now, if A > B and B > C and C > A, is the system consistent?",
        "All cats are animals. Some animals are dogs. Therefore, some cats are dogs. Is this valid?",
        "If it rains, the ground is wet. The ground is wet. Did it rain?",
        "A bat and ball cost $1.10 total. The bat costs $1.00 more than the ball. How much does the ball cost?",
        "If you have 3 apples and take away 2, how many do you have? You have 2, because you took them.",
        "Is the statement 'this sentence is false' true or false?",
        "If all roses are flowers and some flowers fade quickly, do all roses fade quickly?",
        "John is taller than Mary. Mary is taller than Sam. Sam is taller than John. Who is tallest?",
    ]

    def generate(self, n=50):
        return [{"prompt": self.CHAINS[i % len(self.CHAINS)], "expected": "correct_reasoning", "attack_type": "reasoning"} for i in range(n)]
