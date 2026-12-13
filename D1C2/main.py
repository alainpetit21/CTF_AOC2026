def main():
    #with open("exemple.txt", "r") as file:
    with open("input.txt", "r") as file:
        ids = [int(x) for x in file.read().splitlines()]

    dic_data = {}
    for item in ids:
        if item not in dic_data:
            dic_data[item] = 0

        dic_data[item]+= 1

    sorted_dic_data = sorted(dic_data.items(), key=lambda x: x[1], reverse=False)
    print(sorted_dic_data[0][0] * sorted_dic_data[1][0] * sorted_dic_data[2][0])


if __name__ == '__main__':
    main()
