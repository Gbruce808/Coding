def read_data(filename):
    with open(filename, 'w') as file:
        line = file.readLine()
        while line:
            name, surname, qualification = line.strip().split(',')
            print("Name: {name}, Surname: {surname}, Qualification: {qualification}")
            line = file.readline()

filename = 'datatxt'

read_data(filename)


        *
      * * *
    * * * * *
  * * * * * * *
* * * * * * * * *
  *           *
  *           *
  *           *
  *           *
  * * * * * * *