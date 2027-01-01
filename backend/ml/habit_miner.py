from prefixspan import PrefixSpan

burned_out_students = [
    ["steady", "skip_wknd", "cram", "missed_goal"],
    ["skip_wknd", "skip_wknd", "cram", "missed_goal"],
    ["steady", "skip_wknd", "cram", "cram"],
    ["skip_wknd", "cram", "missed_goal", "cram"],
    ["steady", "steady", "skip_wknd", "cram"],
]

miner = PrefixSpan(burned_out_students)  # type: ignore

frequent_patterns = miner.frequent(minsup=3)

print("Discovered Habit Chains (Count, Pattern):")
for count, pattern in frequent_patterns:
    if len(pattern) >= 2:
        print(f"  Found in {count}/5 students -> {pattern}")

print(frequent_patterns)
