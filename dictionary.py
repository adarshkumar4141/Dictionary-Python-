# Dictionary:
# dict (dictionary) is a non-primitive data type in Python
# A Dictionary in Python is a built-in data type used to store data in the form of Key-Value Pairs.

# Student_data={"Name":"Ansh","Roll":101, "City":"Patna"}
# print(Student_data)
# print(type(Student_data))
# print(Student_data["Name"])-this accesss and give element in output.

# print(Student_data.get("Name")) ->.get is also used in same thing.
# print(Student_data["City"])

# print(Student_data.get("Adress")) -this gives none because addresss is not present in Student_data.

# Student={"Name":"Ayush","Age":21}
# print(Student)
# Student.update({"Name":"Adarsh","Age":18}) -.update is used to update the key value pairs.
# print(Student)

# Data={
#     "Name":"Aditya",
#     "Age":"19",
#     "Marks":[10,20,30,40,50],
#     "Passed":True
# }
# print(Data)
# print(type(Data))

# Ways to Create a Dictionary:
# Method 1:Using curly brackets{}

# Result={"Name":"Quad AI","Marks":95}
# print(Result)

# Method 2:Creating an empty dictionary
# K={}
# print(K)
# print(type(K))

# Method 3:Using dict() constructor

# Student=dict(Name="Chauhan",Location="Rajasthan")
# print(Student)

# Method 4:Using dict() with a list of tuples
# college_portal=dict([("Name","Adarsh"),("Age",20)])
# print(college_portal)

# set=dict([("Name","Rahul"),("Roll",202122),("Name","Abhi"),("class",12)])
# print(set)
# print(type(set))

# Accessing Dictionary Elements:
# We can access dictionary values using their keys.

# A.Using Square Brackets[]-Missing key gives key error as a output

# Details={
#     "Name":"Ro45" ,"Class":"Hitman",
#     "Age":18,"Location":"Mumbai"
# }

# print(Details)

# print(Details["Name"])
# print(Details["Class"])

# B.Using get() Method-Missing key gives None as a output
# The get() method retrieves a value using its key.

# Student_data={
#     "Name":"Rakesh","Designation":"Grade B"
# }
# print(Student_data)
# print(Student_data.get("Name"))
# print(Student_data.get("Designation"))
# print(Student_data.get("Salary"))

# Adding Elements to Dictionary:
# We can add new key-value pairs using assignment.

# Data={"Name":"Ashu","City":"Japla"
# }
# print(Data)
# Data["Course"]="BCA"
# Data["Age"]=18
# print(Data)

# Updating Dictionary Elements:
# We can update existing values using their keys.

# data={"Name":"Raj","Marks":70}

# print(data)
# data["Marks"]=95
# print(data)

# Using update() Method:
# The update() method adds new items or updates existing items
# call={"Name":"Parmar","Age":18}

# print(call)

# call.update({"Name":"Adarsh","Age":20})
# print(call)

# Methods of Deleting Elements from Dictionary:
# Python provides multiple methods to delete dictionary elements.

# A.pop() Method:
# Removes the specified key and returns its value

# student={"Name":"Ramesh","Age":20,"City":"Japla"}

# result=student.pop("Age")
# print(student)
# print(result)

# print(student.pop("City","City not found"))


# B.popitem() Method:
# Removes and returns the last inserted key-value pair.

# college={"Name":"Shivaans","Stream":"Arts","Location":"Japla"}
# print(college.popitem())
# print(college)

# Cbse={"Name":"Anubhav","Marks":90,"School":"G.N.Convent School"}
# print(Cbse.popitem())
# print(Cbse)


# C.Del Keyword:
# Deletes a particular key-value pair
# survey={"Name":"Amrit","Age":24}
# del survey["Age"]
# print(survey)

# Result={"Name":"Virat","Runs":203}
# del Result["Runs"]
# print(Result)


# D.clear() Method:
# Removes all elements but keeps the dictionary empty.

# student={"Name":"Rahul","Age":23,"City":"Japla"}

# student.clear()
# print(student)

# selection={"Name":"MSD","Age":45,"Stream":"Cricket"}

# selection.clear()
# print(selection)


# All Imp Dictionary Methods:-
# 1.keys() Method:
# Returns all keys of a dictionary.

# data_={"Name":"Anna","Class":12,"Roll":20}
# print(data_.keys())
# print(data_)

# Record={"Source":"PTI","News":"About Gen-Z"}
# print(Record.keys())
# print(Record)

# 2.values() Method:
# Returns all values in a dictionary.

# student_data={"School":"U.P.S school","Location":"Japla","Board":"CBSE"}
# print(student_data.values())

# survey={"Census":2027,"Agenda":"To know development in rural areas","Stared By":"PMO of India"}

# print(survey.values())

# 3.items() Method:
# Returns all key-value pairs as tuples.
# student={
#     "name": "Adarsh",
#     "age": 19,
#     "marks": 90
# }

# print(student.items())


# 4.get() Method:
# Returns the value of a specified key.

# data_={"Name":"Aakash","Class":"B.tech","Roll":45}
# print(data_.get("Class"))
# print(data_)

# 5.update() Method:
# Adds or updates dictionary items.

# selection={"Name":"RO45","Age":40,"Stream":"Cricket"}

# selection.update({"Age":39})
# print(selection)

# 6.pop() Method:
# Removes a specified key and returns its value.

# result={"Match":"One-Day","Vs":"Ind vs Nz","Date":"27Feb,2027"}
# print(result.pop("Vs"))
# print(result)

# 7.popitem() Method:
# Removes the last inserted item.
# result={"Match":"One-Day","Vs":"Ind vs Nz","Date":"27Feb,2027"}
# print(result.popitem())
# print(result)


# 8.copy() Method:
# Creates a shallow copy of a dictionary.

# result={"Name":"Adarsh Rajput","Class":"B.tech","Aura":"2000%"}
# print(result.copy())


# 9.clear() Method:
# Removes all dictionary elements.
# In Python, after using the .clear() method, you get an Empty Dictionary {}, not None.

# However, there is an important difference:
# .clear() removes all elements from the dictionary.
# The return value of .clear() is None



# result={"Name":"Adarsh Rajput","Class":"B.tech","Aura":"2000%"}
# print(result.clear()) - It gives None as a Output.

# 10.setdefault() Method:  
# Returns the value of a key if it exists. If it does not exist, inserts the key with the specified default value and returns that value.

# student = {
#     "name": "Adarsh",
#     "age": 19
# }

# x = student.setdefault("city", "Patna")

#  print(x)
#  print(student)


# # If the key already exists:
# student.setdefault("name", "Rahul")
# print(student["name"]) ->Instead of giving rahul output gives Adarsh.

# data={"college":"Quad AI","Location":"Patna"}

# x=data.setdefault("Course","B.Tech")
# print(x)
# y=data.setdefault("college","Scalar SOT")
# print(y)- Here,Instead of giving Scalar SOT output gives Quad AI because Quad AI already present as college.


# 11.fromkeys() Method:
# Creates a new dictionary using given keys and a common value
# keys=["name", "age", "course"]

# student = dict.fromkeys(keys, None)

# print(student)


# keys=["Name","Class","Field"]
# data=dict.fromkeys(keys,"Tech")

# print(data)


# Dictionary Iteration(Loops):
# Iteration means accessing dictionary elements one by one using loops.
# A.Loop through keys:
# student={
#     "Name":"Adarsh",
#     "Age":20,
#     "School":"U.P.S"
# }
# for x in student:
#     print(x)

# data={"college":"Quad AI","Location":"Patna"}
# for i in data:
#     print(i)

# B.Using keys() method:
# The keys() method returns all the keys of a dictionary.

# data={
#     "name":"Sahil",
#     "Company":"IT Company",
#     "Based":"Uk"
# }

# for key in data.keys():
#     print(key) 

# player_name={
#     "name":"Vk18",
#     "Country":"India",
#     "Sports":"Cricket"
# }
# for key in player_name.keys():
#     print(key)

# C.Using values() method:
# The values() method returns all values from a dictionary.
# data={
#     "name":"Aarora",
#     "Company":"Banking Company",
#     "Based":"Australia"
# }
# for value in data.values():
#     print(value)


# player_name={
#     "name":"Vk18",
#     "Country":"India",
#     "Sports":"Cricket"
# }
# for value in player_name.values():
#     print(value)


# D.Using items() method:
# The items() method returns both keys and values together.

# college={
#     "Name":"Quad AI",
#     "Type":"Tech School",
#     "Location":"Patna"
# }

# for key,value in college.items():
#     print(key,":",value)

# student={
#     "Name":"Adarsh",
#     "Age":20,
#     "School":"U.P.S"
# }

# for key,value in student.items():
#     print(key,":",value)


# E.Accessing values using keys in a loop:
# You can also use a key to access its corresponding value.
# student={
#     "name":"Adarsh",
#     "age":18,
#     "marks":100
# }
# for key in student:
#     print(key,":",student[key])

# While loop in dictionary:
# We can also iterate through a dictionary using a while loop.
# student={
#     "name": "Adarsh",
#     "age": 18,
#     "marks": 85
# }

# keys=list(student.keys())
# i=0
# while i<len(keys):
#     print(keys[i],":",student[keys[i]])
#     i+=1

# Some Practice Questions:
# Eg1:Print only keys
# data = {"a": 10, "b": 20, "c": 30}

# for key in data.keys():
#     print(key)

# Eg2:Print only values
# data={"a": 10, "b": 20, "c": 30}

# for value in data.values():
    # print(value)

# Eg3:Calculate the sum of all values:

# data = {"a": 10, "b": 20, "c": 30}
# total=0
# for value in data.values():
#     total+=value
# print("Total sum:",total)

# Eg4:Count how many values are greater than 20

# data = {"a": 10, "b": 25, "c": 40, "d": 15}
# count=0
# for value in data.values():
#     if value>20:
#       count+=1

# print("Total Count:",count)

# Eg5: Find the highest value
# data={"a": 10, "b": 50, "c": 30}
# highest=10
# for value in data.values():
#     if value>highest:
#         highest=value

# print("Highest Value:",highest)


# =>Dictionary Comprehension
# Dictionary comprehension is a short way to create a dictionary using a single line of code.

# Syntax:
# {key: value for item in iterable}

# squares={x:x**2 for x in range(1,6)}
# print(squares)
         
# even={x:x**2 for x in range(1,11) if x%2==0}
# print(even)

# odd={x:x**3 for x in range(1,20)if x%2!=0}
# print(odd)


# =>Dictionary Length:
# The len() function returns the total number of key-value pairs.
# student = {
#     "name": "Adarsh",
#     "age": 19,
#     "marks": 85
# }

# print(len(student))


# college={
#     "Name":"Quad AI",
#     "Type":"Tech School"
# }
# print(len(college))


# =>Membership Operators in Dictionary
# Python has two membership operators:
# - in
# - not in
# They check whether a key exists in a dictionary.

# student = {
#     "name": "Adarsh",
#     "age": 19
# }

# print("name" in student)
# print("marks" not in student)


# data={
#     "name":"Sahil",
#     "Company":"IT Company",
#     "Based":"Uk"
# }
# print("name" not in data)
# print("Company" in data)