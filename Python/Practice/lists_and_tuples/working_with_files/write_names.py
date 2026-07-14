def main():
    names = ["Godfrey", "Wade", "Venechia", "Joyce"]


    output_file = open('./lists_and_tuples/working_with_files/names.txt', 'w')

    for name in names:
        output_file.writelines(name)

    output_file.close()

main()