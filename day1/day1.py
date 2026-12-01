f = open('day1/input.txt')
txt = f.read().split("\n")

unique = set(txt)

counter = dict.fromkeys(unique, 0)

for element in txt:
    counter[element] += 1


def big3():
    compare = {'1':0, '2':0, '3':0}

    for k1, v1 in counter.items():
        for k2, v2 in compare.items():
            if v1 > v2:
                compare.pop(k2)
                compare[k1] = v1
                break
    output = 1
    for k in compare.keys():
        output *= int(k)
    print(output)

def low3():
    compare = {'1':1000, '2':1000, '3':1000}

    for k1, v1 in counter.items():
        for k2, v2 in compare.items():
            if v1 < v2:
                compare.pop(k2)
                compare[k1] = v1
                break
    output = 1

    for k in compare.keys():
        output *= int(k)
    print(output)

big3()
low3()