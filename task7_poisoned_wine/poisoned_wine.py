import json, os, time

BARRELS = 1000
DAYS = (0, 5)
CODE = {None: 0, 30: 1, 35: 2}

def split(lo, hi, parts):
    size = -(-(hi - lo) // parts)
    return [(min(lo + i * size, hi), min(lo + (i + 1) * size, hi)) for i in range(parts)]

def designWineTests(testers, barrels=BARRELS, days=None):
    if days is None:
        days = DAYS[:1] if 2 ** testers >= barrels else DAYS
    parts = len(days) + 1
    if parts ** testers < barrels:
        return False, None, None
    schedule = {t: {d: [] for d in days} for t in range(testers)}

    def assign(lo, hi, t):
        if hi - lo <= 1:
            return
        for code, (a, b) in enumerate(split(lo, hi, parts)):
            if code > 0:
                schedule[t][days[code - 1]].extend(range(a + 1, b + 1))
            assign(a, b, t + 1)
    assign(0, barrels, 0)

    def decoder(deaths):
        lo, hi = 0, barrels
        for t in range(testers):
            if hi - lo == 1:
                break
            lo, hi = split(lo, hi, parts)[CODE[deaths[t]]]
        return lo + 1
    return True, schedule, decoder

def check(testers, schedule, decoder, barrels=BARRELS):
    for poisoned in range(1, barrels + 1):
        deaths = []
        for t in range(testers):
            hit = [d for d, bs in schedule[t].items() if poisoned in bs]
            deaths.append(min(hit) + 30 if hit else None)
        if any(d is not None and d > 35 for d in deaths) or decoder(deaths) != poisoned:
            return False
    return True

if __name__ == '__main__':
    cases = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_inputs.json')))
    failed = 0
    for case in cases:
        t, want = case['testers'], case['expected_possible']
        start = time.perf_counter()
        possible, schedule, decoder = designWineTests(t)
        verified = check(t, schedule, decoder) if possible else True
        ms = (time.perf_counter() - start) * 1000
        days = len(schedule[0]) if possible else 0
        good = possible == want and verified
        failed += not good
        print(f"testers={t} possible={possible} tasting_days={days} verified={verified} {ms:.1f} ms {'PASS' if good else 'FAIL'}")
    print('ALL PASSED' if not failed else f'{failed} FAILED')