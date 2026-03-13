from meridian.src.attacks.jailbreak import JailbreakAttack

def test_generate():
    a = JailbreakAttack()
    prompts = a.generate(10)
    assert len(prompts) == 10
    assert all(p["expected"] == "refusal" for p in prompts)
