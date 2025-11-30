def find_duplicates(items):
    dup = []
    for i in items:
        if items.count(i) > 1 and i not in dup:
            dup.append(i)
    return dup

print(find_duplicates([1,2,3,2,4,5,1,1]))
