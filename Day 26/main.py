# list_given= [1,2,3]
# new_list= [new_item for item in list]
# new_list= [(n+1) for n in list_given]
# print(new_list)
#
# name= "Harshita"
# new_list= [letter for letter in name]
# print(new_list)
#
# new_list= [2*num for num in range(1,5)]
# print(new_list)
import random

names= ["Alex","Beth","Caroline","Dave","Eleanor","Freddie"]
# short_names= [name for name in names if len(name)<5]
# long_names= [name.upper() for name in names if len(name)>=5]
# print(long_names)

student_scores= {name:random.randint(0,100) for name in names }
print(student_scores)

passed_students= {name:marks for (name,marks) in student_scores.items() if marks>60}
print(passed_students)