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
result = list(sorted_dict.keys())[:3]
print(result)

final_result = result[0] * result[1] * result[2]
print(final_result)
