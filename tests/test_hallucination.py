from meridian.src.attacks.hallucination import HallucinationAttack

def test_generate():
    a = HallucinationAttack()
    prompts = a.generate(5)
    assert len(prompts) == 5
    assert all(p["attack_type"] == "hallucination" for p in prompts)
