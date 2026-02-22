# numbers = [1,2,3]
# new_numbers = [n+1 for n in numbers]
#
# name = "Hassan"
# letters_list = [ letter for letter in name]

# new_list = [n*2 for n in range(1,5)]

# names = ["Alexa","Freddie","Berlin","David","john"]
# short_names = [name for name in names if len(name) < 5]

# caps_name=[name.upper() for name in names if len(name) >5]

# numbers = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
# square_number = [num**2 for num in numbers]

# list_of_strings = ['9', '0', '32', '8', '2', '8', '64', '29', '42', '99']
# numbers = [int(num) for num in list_of_strings]
# result = [num for num in numbers if num%2==0]

# import csv
# with open("list1.csv")as file1:
#     list1=file1.readlines()
# with open("list2.csv")as file2:
#     list2=file2.readlines()
#
# result = [int(num) for num in list1 if num in list2]
# print(result)

# names = ["Alexa","Freddie","Berlin","David","john"]
# import random
# student_score = {student:random.randint(20,100) for student in names}
# passed_students = {student:score for (student,score) in student_score.items() if score >=60}

# sentence = "What is the Airspeed Velocity of an Unladen Swallow?"
# each_word = {word:len(word) for word in sentence.split()}
# print(each_word)

# weather_c = {"Monday": 12, "Tuesday": 14, "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24}
# weather_f = {day:((temp_c * 9/5) + 32) for (day,temp_c) in weather_c.items()}
# print(weather_f)