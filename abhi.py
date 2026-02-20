
import pandas as pd
df = pd.read_csv(r"C:\Users\DELL\Downloads\customers-100.csv")
print(len(df.columns))
print(df.shape)
print(df.count())
print(df[df['City'].isnull()].to_csv(r"C:\Users\DELL\Downloads\trial_dup.csv"))
#
# import pandas as pd
# df = pd.read_csv("C:/Users/DELL/Downloads/Book1.csv")
# print(df.to_string())
import pyspark
# from pyspark.sql import SparkSession
#
# spark = SparkSession.builder.appName("ReadCSV").getOrCreate()
#
# df = spark.read.csv("C:/Users/DELL/Downloads/Book1.csv", header=True, inferSchema=True)
#
# df.show()
# for i in range(1, 21):
#     if i % 3 == 0 and i % 5 == 0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#         print(i)
current_pwd = "abhishek"
attempt = 3
while attempt > 0:
    pwd = input("enter the password:")
    if pwd == current_pwd:
        print("login succefull")
        break
    else:
        print("wrong password")
        attempt = attempt - 1










































