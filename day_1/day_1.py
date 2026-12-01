buckets = {}

# Open file
with open("day_1/day_1.txt") as file:

    # Go through each line
    for num in file:
        if num.strip() not in buckets:
            buckets[num.strip()] = []
        
        buckets[num.strip()].append(num.strip())

longest_list = max(buckets.values(), key=len)
print(f"Most frequent: {longest_list}")

second_longest = sorted(buckets.values(), key=len, reverse=True)[1]
print(f"Second most frequent: {second_longest}")

third_longest = sorted(buckets.values(), key=len, reverse=True)[2]
print(f"Third most frequent: {third_longest}")