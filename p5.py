s = input()
v = c = b = 0
for ch in s:
	if ch.lower() in "aeiou":
		v += 1
	elif ch == " ":
		b += 1
	elif ch.lower() in "bcdfghjklmnpqrstvwxyz":
		c += 1
print("Vowels:", v)
print("Consonants:", c)
print("Blanks:", b)

