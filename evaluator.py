"""Lesson 1: compare simulated assistant claims with a synthetic source."""

RECORD = {"visit": "DEMO-01", "status": "scheduled"}
ANSWERS = [{"status": "scheduled"}, {"status": "completed"}]


def matches_status(record, answer):
    return answer["status"] == record["status"]


if __name__ == "__main__":
    for answer in ANSWERS:
        verdict = "PASS" if matches_status(RECORD, answer) else "FAIL"
        print(f"{verdict}: claimed {answer['status']}, source says {RECORD['status']}")
