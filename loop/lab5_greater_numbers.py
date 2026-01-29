def find_greater(x_list, x_num):
    greater_list = []
    for num in x_list:
        if num > x_num:
            greater_list.append(num)
    return greater_list
result = find_greater([11, 35, 46, 2, 104, 43, 41, 8], 10)    
print(result)