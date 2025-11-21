import sys

scores = [int(x) for x in sys.argv[1:]]

total = sum(scores)
avg = total / len(scores)

print("Sum =", total)
print("Average =", avg)