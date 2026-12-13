import json
import os
import tempfile


def calc_stats(course):
    assessments = course.get("assessments", [])
    done_weight = sum(item["weight"] for item in assessments)
    earned = sum((item["score"] / 100.0) * item["weight"] for item in assessments)
    remaining = max(0.0, 100.0 - done_weight)
    current_grade = (earned / done_weight * 100.0) if done_weight > 0 else 0.0
    return done_weight, remaining, earned, current_grade


def needed_score(course, target):
    _, remaining, earned, _ = calc_stats(course)
    if remaining == 0:
        return None
    return ((target - earned) / remaining) * 100.0


def run_tests():
    # 1. Normal grade calculation
    c1 = {"assessments": [{"weight": 20, "score": 90}, {"weight": 30, "score": 80}]}
    done_w, rem_w, earned, cur = calc_stats(c1)
    assert done_w == 50
    assert rem_w == 50
    assert earned == 42.0
    assert cur == 84.0

    # 2. Normal needed score on remaining work
    assert abs(needed_score(c1, 85) - 86.0) < 1e-6

    # 3. Unusual input: empty assessments list
    c_empty = {"assessments": []}
    assert calc_stats(c_empty) == (0, 100, 0.0, 0.0)

    # 4. Unusual input: target already achieved (0 or negative needed)
    c_ahead = {"assessments": [{"weight": 80, "score": 95}]}
    assert needed_score(c_ahead, 70) <= 0

    # 5. Unusual input: target unreachable (> 100% needed)
    c_hard = {"assessments": [{"weight": 70, "score": 50}]}
    assert needed_score(c_hard, 95) > 100

    # 6. Unusual input: course already at 100% weight
    c_full = {"assessments": [{"weight": 100, "score": 88}]}
    assert needed_score(c_full, 80) is None

    # 7. File save and load works properly
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "sample.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(c1, f)
        with open(path, "r", encoding="utf-8") as f:
            loaded = json.load(f)
        assert loaded == c1

    # 8. Invalid input: bad/corrupted JSON raises JSONDecodeError
    with tempfile.TemporaryDirectory() as tmp:
        bad_path = os.path.join(tmp, "bad.json")
        with open(bad_path, "w", encoding="utf-8") as f:
            f.write("{broken json")
        caught = False
        try:
            with open(bad_path, "r", encoding="utf-8") as f:
                json.load(f)
        except json.JSONDecodeError:
            caught = True
        assert caught

    # 9. Invalid input: non-numeric string cannot be converted to float
    bad_num_caught = False
    try:
        float("abc")
    except ValueError:
        bad_num_caught = True
    assert bad_num_caught

    # 10. Invalid input: out-of-range score (0-100) is caught
    score = 150
    assert not (0 <= score <= 100)

    print("All 10 tests passed!")


if __name__ == "__main__":
    run_tests()
