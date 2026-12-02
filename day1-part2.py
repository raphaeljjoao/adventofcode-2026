values = list(map(int, input().split()))
print(values)

dicto = {}

for v in values:
    if (v in dicto):
        dicto[v] += 1
    else:
        dicto[v] = 1

print(dicto)

sorted_dict = dict(sorted(dicto.items(), key=lambda item: item[1], reverse=True))
result1 = list(sorted_dict.keys())
print(result1)
result2 = result1[len(result1)-3:]
print(result2)

final_result = result2[0] * result2[1] * result2[2]
print(final_result)
