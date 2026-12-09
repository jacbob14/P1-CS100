def report(values, offset):
    smallest = values[0]
    largest = values[0]
    for item in values:
        if item < smallest:
            smallest = item
        if item > largest:
            largest = item
    return smallest + offset, largest + offset
        

list_input = input().split()
real_list = []
for item in list_input:
    real_list.append(int(item))
int_input = int(input())

print(report(real_list, int_input))
