def main():
    scores = get_scores()
    total = get_total(scores)
    lowest = min(scores)
    total -= lowest
    average = total / (len(scores) -1)

    print(f'Average with the lowest score dropped: {average}')

def get_scores():
    test_scores = []
    again = 'y'

    while again == 'y':
        value = float(input('Enter a test score: '))
        test_scores.append(value)

        print('Do you want to add another score? ')
        again = input('y = yes, anythoing else = no: ')
        print()

    return test_scores

def get_total(value_list):
    total = 0.0

    for num in value_list:
        total += num

    return total

if __name__ == '__main__':
    main()
