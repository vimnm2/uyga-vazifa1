set1 = {4, 5, 6, 7, 8, 9}
set2 = {5, 6, 7, 10, 11}

non_common_sum = sum(set1 ^ set2)
common_sum = sum(set1 & set2)

print(non_common_sum - common_sum)
