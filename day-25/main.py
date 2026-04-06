# with open("./weather_data.csv", 'r') as weathers:
#     weather = weathers.readlines()
#     print(weather)

# import csv
# with open("./weather_data.csv", 'r') as weathers:
#     data = csv.reader(weathers)
#     temperatures = []
#     for row in data:
#         print(row)
#         if row[1] != 'temp':
#             temperatures.append(int(row[1]))
#     print(temperatures)

import pandas

# data = pandas.read_csv("weather_data.csv")
# # print(data)
# # print(data["temp"])
#
# # data_dict = data.to_dict()
# # print(data_dict)
# #
# # temp_list = data["temp"].to_list()
# # print(temp_list)
# #
# # avg_temp = data['temp'].mean()
# # max_temp = data['temp'].max()
# #
# # print(avg_temp)
# # print(max_temp)
# # monday = data[data.day == "Monday"]
# # monday_temp_c = monday.temp.to_list()
# # print(monday_temp_c)
# # money_temp_f = []
# # for temp in monday_temp_c:
# #     f = (temp * (9/5)) + 32
# #     money_temp_f.append(f)
# # print(money_temp_f)
# # print(data[data.temp == data.temp.max()]
#
# #create a dataframe from scratch
# data_dict = {
#     "Students": ["Seoin", "Angela", "Henry"],
#     "Scores": [76, 56, 65]
# }
# data_ = pandas.DataFrame(data_dict)
# data_.to_csv("new_data.csv")

data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
fur_color = data["Primary Fur Color"]
squirrel_count = fur_color.value_counts()
squirrel_count_dict = squirrel_count.to_dict()
color = []
count = []
for key in squirrel_count_dict:
    color.append(key)
    count.append(squirrel_count_dict[key])

data_dict = {
    "Fur Color": color,
    "Count": count
}
data_ = pandas.DataFrame(data_dict)
data_.to_csv("squirrel_count.csv")
