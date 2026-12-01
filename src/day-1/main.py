import pandas as pd

data = pd.read_csv("./id-list.csv", header=None)

list_of_ids = data[0].tolist()

prevMap = {}

for num in list_of_ids:
    if num not in prevMap:
        prevMap[num] = 1
    elif num in prevMap:
        prevMap[num] += 1

sortedPrevMap = sorted(prevMap, key=prevMap.get, reverse=True)

print(sortedPrevMap)

mostCommonIDs = list(sortedPrevMap)[:3]

mutipleOfMostCommonIDs = 1

for num in mostCommonIDs:
  mutipleOfMostCommonIDs *= num

# part 1 answer
print(f"Mutiple of Most Common IDs: {mutipleOfMostCommonIDs}")

leastCommonIDs = list(sortedPrevMap)[-3:]

mutipleOfLeastCommonIDs = 1 

for num in leastCommonIDs:
  mutipleOfLeastCommonIDs *= num

# part 2 answer
print(f"Mutiple of Least Common IDs: {mutipleOfLeastCommonIDs}")

