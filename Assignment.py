#Q1
Market_list = [ "Yam", "Tomato", "Onion"]
Market_list.append("Fish")
print (Market_list)

#Q2
Grades = [ 80,90,70]
Grades.insert(1, 85)
print(Grades)

#Q3

Gadgets = ["Laptop", "Phone", "Tablet", "Phone"]
Gadgets.remove("Phone")
print(Gadgets)


#Q4

List_colors = [ "Red", "Blue", "Green"]
List_colors.clear()
# del List_colors
# print(List_colors)


#Q5
List_votes = ["Yes","No","Yes","Yes", "No"]
votes_yes =List_votes.count("Yes")
print(votes_yes)

#Q6
Alphabet = ["a", "b", "c", "d", "e","f"]
print(Alphabet [2:5])

#Q7
Students = ["Kofi", "Ama", "Yaw"]
print(Students[::-1])


#Q8

List_A = [ 1,2]
List_B = [3, 4]
List_A.extend(List_B)
print(List_A)

#Q9
Given_cities = ["Accra", "Kumasi", "Tamale",]
Remove_city = Given_cities.pop(2)
print(Remove_city)
print(Given_cities)

#Q10

List_items = ["Pen", "Ruler", "Eraser"]
print(List_items[1])


#SECTION 2 : TUPLES & DATA TYPES :

# #Q1 

# Student_info = ("Araba", 20)
# Student_info [1] = 21
# print(Student_info)     #TypeError: 'tuple' object does not support item assignment

#Q2
Tuple = (1,2,3)
Temporal_List = list(Tuple)
Temporal_List.append(4)
Tuple = Temporal_List
print (Tuple)

#Q3
Given_data = (10, 20, 10, 30, 10)
Data_10 = Given_data.count(10)
print(Data_10)

#Q4

Colors = ( "Red", "Blue", "Green")
print(Colors[1]) 

#Q5

Tuple_coords = (5.6, -0.1)
lat,lon = Tuple_coords
print( lat)
print ( lon)

#Q6
Nest = [8, 9]
Tuple = (5,10)
Nest.insert(0,Tuple)
print(len(Nest))


#Q7
Given_numbers =( 10,20,30,40,50)
print( Given_numbers[3:5])

#Q8

My_list = [ 1,2 ]
My_list.extend((3, 4))
print(My_list)      #[1, 2, 3, 4]


#Q9
my_tup = (1,2)
del my_tup 


#10

X = (5)
Y = (5,)
print(type(X))    #<class 'tuple'>
print(type(Y))


