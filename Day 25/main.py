import pandas as pd
data= pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20250824.csv")
gray_squirrels_count= len(data[data["Primary Fur Color"]== "Gray"])
cinnamon_sq_count= len(data[data["Primary Fur Color"]== "Cinnamon"])
black_sq_count= len(data[data["Primary Fur Color"]== "Black"])
print(gray_squirrels_count, cinnamon_sq_count, black_sq_count)

data_dict= {
    "color": ["Gray","Cinnamon","Black"],
    "number of squirrels": [gray_squirrels_count,cinnamon_sq_count,black_sq_count]
}
data_csv= pd.DataFrame(data_dict)
data_csv.to_csv("squirrels.csv")






















# # # with open("weather_data.csv") as file:
# # #     data= file.readlines()
# # #     print(data)
# #
# # # import csv
# # # with open("weather_data.csv") as file:
# # #     data= csv.reader(file)
# # #     temp=[]
# # #     for rows in data:
# # #         if rows[1] != 'temp':
# # #             temp.append(int(rows[1]))
# # #     print(temp)
# #
# import pandas as pd
# # data= pd.read_csv("weather_data.csv")
# # # print(data["temp"])
# # data_dict= data.to_dict()
# # # print(data_dict)
# #
# # temp_list= data["temp"].to_list()
# # # print(temp_list)
# # # print(data["temp"].mean())
# # # print(data["temp"].max())
# #
# # #get col
# # # print(data.temp)
# # # print(data["temp"])
# #
# # #get row
# # print(data[data.day == "Monday"])
# # print(data[data.temp== data["temp"].max()])
#
#
# data_dict= {
#     "students": ["Aaron", "Billie", "Cheeky"],
#     "marks": [69,89,92]
# }
#
# data= pd.DataFrame(data_dict)
# data.to_csv("sample.csv")