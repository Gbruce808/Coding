import numpy

array = [85, 92, 78, 65, 88, 95, 74, 89, 70, 85]

mean = numpy.mean(array)
median = numpy.median(array)
std_diff = []

for num in array:
    difference = num - mean
    sqrd_diff = difference**2
    std_diff.append(sqrd_diff)  # Corrected this line

average_diff = numpy.mean(std_diff)

std_deviation = numpy.sqrt(average_diff)

print(std_deviation)