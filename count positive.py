def count_positive(a):
    count = 0
    for x in a:
        if x > 0:
            count += 1
    return count

a = [-3, 5, 0, 7, -2, 4]
print("нәтиже: ", count_positive(a))