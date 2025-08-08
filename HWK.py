dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}

print(dict)

check = int(input("number you want to check the frequency of: "))


n = list(dict.values()).count(check)

print(f"{check} appears {n} times")

