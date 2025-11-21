
import sys

# Expecting a list of numbers
if len(sys.argv) > 1:
    scores = [int(x) for x in sys.argv[1:]]
    print("User provided scores.")
else:
    print("Scores not provided. Using default values.")
    scores = [10, 20, 30, 40, 50]   # default scores

total = sum(scores)
avg = total / len(scores)
maximum = max(scores)
minimum = min(scores)

print("Scores =", scores)
print("Sum =", total)
print("Average =", avg)
print("Maximum =", maximum)
print("Minimum =", minimum)