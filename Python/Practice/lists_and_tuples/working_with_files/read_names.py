def main():
    
    input_file = open('./lists_and_tuples/working_with_files/names.txt', 'r')

    names = input_file.readlines()
    
    input_file.close()
    
    for index in range(len(names)):
        names[index] = names[index].rstrip('\n')

    print(names)

main()