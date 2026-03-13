class AttackBase:
    name = "base"
    category = "general"
    def generate(self, n=50):
        raise NotImplementedError
