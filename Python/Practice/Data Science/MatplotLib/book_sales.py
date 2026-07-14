import matplotlib.pyplot as plt
import numpy as np

data = {
        '2019' : [120, 95, 55, 80],
        '2020' : [110, 100, 65, 85],
        '2021' : [130, 110, 70, 75],
        '2022' : [125, 115, 75, 90],
        '2023' : [140, 120, 80, 95],
    }

genres = ['Fiction', 'Non-Fiction', 'Childrens Books', 'Text Books']
colors = ['blue', 'red', 'yellow', 'lightgray']

years = list(data.keys())
fiction = [data[year][0] for year in years]
non_fiction = [data[year][1] for year in years]
childrens_books = [data[year][2] for year in years]
textbooks = [data[year][3]for year in years]

x_axis = np.arange(len(years))

fig, ax = plt.subplots(figsize = (10,6))

bar1 = ax.bar(x_axis, fiction, label='Fiction', color=colors[0])
bar2 = ax.bar(x_axis, non_fiction, bottom=fiction, label="Non-Fiction", color=colors[1])
bottom_children = np.array(fiction) + np.array(non_fiction)
bar3 = ax.bar(x_axis, childrens_books, bottom=bottom_children, label='Childrens Books', color=colors[2])
bottom_textbooks = bottom_children + np.array(childrens_books)
bar4 = ax.bar(x_axis, textbooks, bottom=bottom_textbooks, label='Textbooks', color=colors[3])


# Title
ax.set_title('Bookstore Sales by Genre (2019-2023)')
ax.set_xlabel('Year')
ax.set_ylabel('Sales (in thousand of dollars)')
ax.set_xticks(x_axis)
ax.set_xticklabels(years)
ax.legend()

# Labels on each segment
def add_labels(bar_container):
 for bar in bar_container:
    height = bar.get_height()
    if height > 0:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_y() + height /2,
            f'{int(height)}',
            ha = 'center', va = 'center', fontsize = 8
 )
add_labels(bar1)
add_labels(bar2)
add_labels(bar3)
add_labels(bar4)


plt.tight_layout()
plt.show()

#print(x_axis)



# print(years)
# print(fiction)
# print(non_fiction)
# print(childrens_books)
# print(textbooks)