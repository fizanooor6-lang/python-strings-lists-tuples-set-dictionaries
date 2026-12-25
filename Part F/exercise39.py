#task39
name = "abdullah"

vowels = set(name) & set("aeiou")

result = list(vowels)
result.sort()

print(result, len(result))