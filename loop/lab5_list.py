def create_list():
    list = ['PlayStation', 'Xbox', 'Steam', 'iOS', 'Google Play']
    return list


def get_info(list):
    i = (list[0])
    j = (list[-2])
    k = (len(list))
    info = (i, j, k)
    return info


def get_partial(list):
    new_list = []
    new_list = list[1:4]
    return (new_list)


def get_last_three(list):
    new_list = []
    new_list.append(list[-1])
    new_list.append(list[-2])
    new_list.append(list[-3])
    return new_list


def double_list(list):
    new_list = list * 2
    return new_list


def amend(list):
    new_list = list
    new_list[1] = "None"
    new_list.append("Bye")
    return new_list


def main():
    test_list = create_list()
    print(test_list)
    print(get_info(test_list))
    print(get_partial(test_list))
    print(get_last_three(test_list))
    print(double_list(test_list))
    print(amend(test_list))
main()