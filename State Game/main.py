# with open("weather_data.csv") as data_file:
#     data = data_file.readlines()
#     print(data)
#
# import csv
#
# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#
#     temperatures =[]
#     for row in data:
#         if row[1] != "temp":
#             temperatures.append(int(row[1]))
#     print(temperatures)

# import pandas
# data = pandas.read_csv("weather_data.csv")

# print(data["temp"])
#
# data_dict = data.to_dict()
# print(data_dict)

# data_list = data["temp"].to_list()
# sum=0
# list_lenght = len(data_list)
# for data in data_list:
#     sum +=data
# average = (sum/list_lenght)
# print(average)

# temp_list = data["temp"].to_list()

# average = sum(temp_list)/len(temp_list)
# print(average)

# print(average(temp_list))

# print(data["temp"].max())

##Get data in column
# print(data["temp"])
# print(data.temp)

## Get Data in row
# print(data[data.day == "Monday"])

## Get data of row having Maximum temp
# print(data[data.temp == data.temp.max()])

# #Convert Mondays temp from celsius to fahrenheit
# Monday = data[data.day == "Monday" ]
# c_temp =Monday.temp
# f_temp =9/5 *c_temp+32
# print(f_temp)
#
# #Create dataframe from scratch
# data_dict = {
#     "students":["Amy","james","Angela"],
#     "scores":["89","78",67]
# }
# data = pandas.DataFrame(data_dict)
# data.to_csv("new weather_data.csv")

import pandas

data = pandas.read_csv("4. 2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
red_squirreals = len(data[data["Primary Fur Color"] == "Cinnamon"])
gray_squirreals = len(data[data["Primary Fur Color"] == "Gray"])
black_squirreals = len(data[data["Primary Fur Color"] == "Black"])

data_dict = {
    "Fur color":["red","gray","black"],
    "Count":[red_squirreals,gray_squirreals,black_squirreals]
}
file = pandas.DataFrame(data_dict)
file.to_csv("Squirreals.csv")