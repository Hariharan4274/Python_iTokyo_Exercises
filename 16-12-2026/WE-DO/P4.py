scores = [70, -1, 90, 70, 90, 101, 85]
valid_scores = []

for score in scores:
    if score >= 0 and score <= 100:
        valid_scores.append(score)

unique_scores = []

for score in valid_scores:
    if score not in unique_scores:
        unique_scores.append(score)

unique_scores.sort()

print("Valid Scores:", valid_scores)
print("Largest Score:", unique_scores[-1])

if len(unique_scores) >= 2:
    print("Runner-up Score:", unique_scores[-2])
else:
    print("No runner-up")
