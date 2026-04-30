import sys

shift = int(sys.argv[1])

text = sys.stdin.read().upper()

result = ""

for ch in text:
    if 'A' <= ch <= 'Z':
        result += chr((ord(ch) - 65 + shift) % 26 + 65)

# print in blocks of 5 letters, 10 blocks per line
for i in range(0, len(result), 50):
    line = result[i:i+50]
    print(" ".join(line[j:j+5] for j in range(0, len(line), 5)))
