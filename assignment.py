# collect input for name
# name = input("please enter your name:")

# collect input for user color
# color = input("please enter your favorite color:")

# print message
# print(f"{name} loves the color {color}!")

# concatenations
# a = "Hello"
# b = "World"

# 1. + operator
# print (a + '' '' + b)

# 2. join method
# print (" ".join([a,b]))

# 3. f-string
# print(f"{a} {b}")


# 4. format method
# print(" {} {}".format(a,b))

# 5. % operator
# print("%s %s" % (a))


# Assignment 3
# explore data conversion and write a script to convert to any data type to another


# implicit conversion
# a = 6
# b =2.5
# print(a+b)

# c ="10"
# d = 6
# print(c+d)
# print(int(c)+d)

# explicit conversion

# con int to string
# e = 10
# print(str(e) + "is an integer")

# con float to int
# f = 3.14
# print(int(f))

# con string to list
# g ="master chief"
# print(list(g))

# con tuple to list
# h =(0,1,2,3,4)
# print(list(h))




# assignment 4
# build dynamic even and odd number checker

# getting user input
# num = input("Enter a number")

# con input to integer
# num =int(num)

# con integer to string
# str_num =str(num)

# checking the last character of string
# last_char =str_num[-1]

# if last character is 0,2,4,6, or 8 then the number is even
# if last_char in ['0', '2', '4','6','8']:
#    print (num, "is even")

# if last character is not 0,2,4,6, or 8 then the number is odd
# if last_char in ['1', '3', '5', '9']:
    # print (num, "is odd")



# Assignment 5 19/8/24
    # guess game and check for possible conditions and it should not crash
        

# secret_word1="apple"
# secret_word2="banana"
# secret_word3="cherry"

# print("Welcome to word guess game")
# print("Try to guess the secret fruit")

# user_guess =input("Guess the word: ")

# if user_guess == secret_word1 or user_guess==secret_word2 or user_guess==secret_word3:
    # print("congratulations! you won.")
# else:
    # print("wrong guess. Try again")    



# build a dynamic weight converter to convert from kg to pound or ounce:use method split,strip, isdigit and any string 
# method that is applicable to your application


# weight = input("Enter weight in kg: ")

# splitting value into value and unit
# weight_parts= weight.split()

# value is a digit
# if weight_parts[0].strip().replace('.', '',).isdigit():
#     kg = float(weight_parts[0].strip())

#     # conversion
#     pounds = kg * 2.20462
#     ounce = pounds * 16

#     print(f"{kg} kg is equal to:")
#     print(f"{pounds} pounds")
#     print(f"{ounce} ounce")
# else:
#     print("invalid input.") 
      

    # instructor correction
# user =input('Enter your weight in kg or ibs for (pounds): ').lower()
# if user.endswith("kg"):
#     split_value=user.split('kg')
#     result=int(split_value[0]) / 2.20462
#     result=round(result , 3)
#     print()
#     print(f"your weight from kg to pounds is {result} ibs")
# elif  user.endswith("kg"):
#     split_value=user.split('kg')
#     result=int(split_value[0]) * 2.20462
#     result=round(result , 3)
#     print()
#     print(f"your weight from pounds to kg is {result} kg") 
# else:
#     print("Invalid entry")     



    # build an application that checks students in at sqi if they are student collect their name and append it into a list
# build a palindrome checker using slicing make it dynamic



# checking students in assignment re

# storing student names in an empty list
# student_list=[]

# # asking if they are students or not
# user_type=input("Are you a student? (yes/no):")

# if user_type.lower()=="yes":

# # asking for name and  appending into a list
#    name =input("Enter your name: ")
#    student_list.append(name)
#    print("Welcome to SQI, "+name+" !" )
# elif user_type.lower=="no":

#     # new entry for new students
#    name=input("Enter your name: ")
#    user_info=input("Enter your designation:")
#    print("Hello,"+name+" ("+user_info+")!")
# else:
#     print("Invalid input.")

#     print("current student list:", student_list) 
    

# new approach for students check-in
# students_id=[('Masterchief','paid'),('Olawale','half-payment'),('tunde','debtor')]

# staff_id=[('Anonymous','021'),('tunde','023')]

# user_data =input("Welcome to SQI COLLEGE OF ICT  Kindly identify yourself 1.Staff 2.student 3.Visitor 4.None of the above           option:").strip

# if user_data =='1':
#     staff_id = input('ID: ').strip()
#     staff_name=input('first name: ').strip().capitalize()

#     names=[]
#     ID=[]

#     for name,id in staff_id:
#          names.append(names)
#          ID.append(id)

#     if staff_name in names and staff_id in ID:
#        print('Access granted') 
#     else:
#        print('Access denied')

# elif user_data =='2' or user_data.strip().capitalize()=='student':
#     student_name=input('first name: ').strip().capitalize()

#     student_fnames=[]
#     payment_status=[]

#     for stud,status in students_id:
#         student_fnames.append(stud)
#         payment_status.append(status)

#     if student_name in student_fnames:
#         print(f"welcome {student_fnames},kindly wait lets verify your payment status") 

#         _index =student_fnames.index(student_fnames)
#         _status=payment_status[_index]

#     if _status == 'paid':
#         print(f"Great welcome {student_fnames}")
#     else:
#         print(f"{student_fnames},your payment status is {_status} kindly check frontdesk")
# else:
#     print("record not found")  
#                           



# updated version of check in application using some functions

# registered_students= [{
#         'name':'Master Chief',
#         'age': '20',
#         'department':'Data science',
#         'matric_no':'20415',
#     }]

# def launching_page():
#     print("Welcome to SQI college of ICT ")
#     print()
#     print("How may we be of help to you today? ")

# def login():
#     matric_number=input("Enter your matric number:")
#     for student in registered_students:
#         if student['matric_number'] == matric_number:
#             print("Student checked in successfully") 
#             return True
#     print("student not found. Please kindly register first.")
#     return False

# def register():
#     name=input("Enter your name: ").lower
#     age=input("Enter age: ").isdigit
#     department=input("Enter your choice department: ").lower
#     matric_number=input("Enter your matric number: ").isdigit
#     student= {
#         'name':name,
#         'age':age,
#         'department':department,
#         'matric_number':matric_number
#     }
#     registered_students.append(student)
#     print("Student registered successfully ")
#     print("Please make sure you pay your tuition fee ")
#     print("Welcome once again to SQI college of ICT as a registered student.")

# def main():
#     launching_page()
#     while True:
#         print("1. Login( for Existing students)")
#         print("2. Register(for new students)")
#         print("3. Exit")
#         choice=input("Enter choice: ")
#         if choice =="1":
#            if login():
#                break
            
#         elif choice =='2':
#             register()
#         elif choice =='3':
#             break    
#         else:
#             print("Invalid choice. Please try again.")
#             print("\nRegistered students: ")
#         for student in registered_students:
#          print(f"name:{student['name'],:{student['matric_number']}}")          

# if __name__ =='_main_':
#     main()     



# Re updated chheckin
# print("Welcome to SQI College of ICT ")
# print("1. Login(Existing student)")
# print("2.Register (New Student)")

# students=[
#     {"name":"masterchief", "department":"data science", "matric_number":"c25045"}
# ]

# def login():
#     matric_number=input("Enter your matric number: ")
#     student_found=False
#     for student in students:
#         if student["matric_number"]==matric_number:
#             print("login successfully")
#             student_found=True
#         if student_found:
#             print("Proceeding to check your info ") 
#     if not student_found:
#        print("student not found please register first.")       

# def register():
#     name=input("Enter your name: ")
#     department=input("Enter your choice department: ")
#     matric_number=input("Enter your matric number: ")
#     students.append({"name":name, "department":department ,"matric_number":matric_number}
# )
#     print("Registration successful")
    

# while True:
#     choice=input("Enter your choice (1/2): ")
#     if choice=="1":
#         login() 
#         # break
#     elif choice=="2":
#         register()
#         # break
#     else:
#         print("Invalid choice")                   


# print("hello work")



#    creating a palindrome checker
# word=input("Enter a word: ").strip().lower().split


# checking if words is equal to the reverse
# if word==word[::-1]: 
    # print(word,"is a palindrome. ")
# else:
    # print(word, "is not a palindrome")    







# creating multiplication table
# n=10

# for i in range(1, n+1):
#     print(i, end='\t')
# print()

# print('-' * (n*5))

# for i in range(1, n+1):
#     print(i, end='\t')
#     for j in range(1, n+1):
#         print(i *j,end='\t')
#     print()    


# staking game
# fruits=["apple" , "banana" ,"cherry" , "grape" , "pawpaw" , "watermelon"]
# balance=100
# play_again="yes"

        
# while balance > 0:
#     fruits=fruits[::-1]

#     winning_fruit=fruits.pop(len(fruits)//2) 
    
#     print(f"Balance: #{balance}")
#     stake=int(input("Enter your stake (#1-#100): "))
    
#     if stake < 1 or stake > balance:
#         print("Invalid stake. Please try again.")
#         stake=int(input("Enter your stake (#1-#100): "))
    
#     print("fruits:")
#     for i,fruit in enumerate(fruits):
#         print(f"{i+1}. {fruit}")

#     guess=input("Guess the fruit: ")
#     # winning_fruit=fruits.pop(2)

#     if guess.lower()==winning_fruit.lower():
#         print("You got it right!") 
#         balance += stake
#     else:
#         print("You are wrong.Try again ")
#         balance -= stake

#     fruits.append(winning_fruit) 

#     play_again=input("Do you want to continue? (yes/no):  ")
#     # if play_again.lower()=="no":
#     #     balance=0

#     print(f"Game over.final balance:# {balance}")              


# USSD Application

# def ussd_code():
#     print("Enter USSD code (e.g *323#): ")
#     ussd_input=input()

#     if ussd_input!="*323#":
#         print("invalid input")
#         ussd_code()
#     print("Welcome to MTN mobile services ")
#     print("1. Check Balance ")
#     print("2. Buy Data")
#     print("3. Transfer Airtime")

#     choice=input("Enter your choice (1/2/3): ")

#     if choice=='1':
#         print("Your balance is N10,000")
#     elif choice=='2':
#         print("Select data plan: ")
#         print("1. 1GB- N500 ") 
#         print("2. 5GB-N3000")
#         data_choice=input("Enter your data choice (1/2):") 
#         if data_choice=="1":
#             print("You have successfully purchased 1GB for N500")
#         elif data_choice=="2":
#             print("You have successfully purchased 5GB for N3000") 
#     elif choice=='3':
#         print("Enter the recipient phone number: ")
#         recipient_number=input()
#         amount=input()
#         print(f"You have successfully transferred {amount} to {recipient_number} ")
    

# ussd_code()                                




# def register_students():
#     num_Students=int(input("Enter the number of students to register: "))
#     students=[]
#     for i in range(num_Students):
#         name=input("Enter name of students {i+1}: ")
#         students.append({"name":name, "score":0})
#     return students


# def quiz(students):
#     questions=[
#         {"question":"what is the capital of Nigeria?", "answer":"Abuja"},
#         {"question":"what is the largest planet in our solar system?", "answer":"Jupiter"},
#         {"question":"who painted the Mona Lisa?", "answer":"Leonardo da vina"}
#     ]
#     for student in students:
#         print(f"\n{student['name']}'s turn.")
#         for question in questions:
#             answer=input(question["question"] +" ")
#             if answer.lower()==question["answer"].lower():
#                 student["score"] +=1
#         return students

# def main():
#     while True:
#         print("\n1.Register and take quiz")
#         print("2.Exit")
#         choice=input("Enter your choice: ")
#         if choice=="1":
#             students=register_students()
#             students=quiz(students)
#             winner=max(students, key=lambda x: x["Score"])
#             print(f"\nThe winner is {winner['name']} with a score of {winner['score']}")
#         elif choice=="2":
#             break
#         else:
#             print("Invalid choice. Please try again")

# if __name__ =="_main_":
#     main()                


# registered_users={}

# def register():
#     name=input("Enter your name: ")
#     email=input("Enter your email: ")
#     password=input("Enter your password: ")

#     registered_users[name]={
#         "email":email,
#         "password":password
#     }

#     print(f"Registration successful, {name}")

# participants=[]

# def take_quiz():
#     num_participants=int(input("Enter the number of participants: "))

#     for i in range(num_participants):
#         name=input(f"Enter participant {i+1}'s name: ")
#         participants.append(name)

#     print("Participants registered successfully")    


# quiz_questions=[
#         {"question":"what is the capital of Nigeria?", "answer":"Abuja"},
#         {"question":"what is the largest planet in our solar system?", "answer":"Jupiter"},
#         {"question":"who painted the Mona Lisa?", "answer":"Leonardo da vina"}
#     ]


# participant_scores={}

# def ask_questions():
#     for participant in participants:
#         score=0
#         print(f"\n{participant}'s turn")
#         for question in quiz_questions:
#             answer=input(question["question"] + " ")
#             if answer.lower()==question["answer"].lower():
#                 score+=1
#         participant_scores[participant]=score
#         print(f"{participant}'s score: {score}")


# def display_results():
#     print("\nQuiz results:")
#     for participant,score in participant_scores.items():
#         print(f"{participant}:{score}")  

#     winner=max(participant_scores,key=participant_scores.get)
#     print(f"\nThe winner is {winner} with a score of {participant_scores[winner]}")


# def take_quiz():
#     num_participants=int(input("Enter the number of participants: "))

#     for i in range(num_participants):
#         name=input(f"Enter participant {i+1}'s name: ")
#         participants.append(name)
                      


#     ask_questions()
#     display_results()


# def login():
#     name=input("Enter your name: ")
#     password=input("Enter your password: ")

#     if name in registered_users and registered_users[name]["password"]==password:
#         print("Login successfully")
#         take_quiz()
#     else:
#         print("Invalid name or password. please try again.")
#         login()    



# def main():
#     while True:
#         print("1.Register")
#         print("2.Take a Quiz")
#         print("3.Quit")
#         choice=input("Enter your choice: ")
#         if choice=='1':
#             pass
#         elif choice=='2':
#             pass
#         elif choice=='3':
#             break
#         else:
#             print("Invalid choice. Please try again")


















registered_users = {}
participants = []
participant_scores = {}
quiz_questions = [
    {"question": "What is the capital of Nigeria?", "answer": "Abuja"},
    {"question": "What is the largest planet in our solar system?", "answer": "Jupiter"},
    {"question": "Who painted the Mona Lisa?", "answer": "Leonardo da Vinci"}
]

def register():
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    password = input("Enter your password: ")
    
    registered_users[name] = {
        "email": email,
        "password": password,
        "score": 0
    }
    
    print(f"Registration successful, {name}!")

def login():
    while True:
        name = input("Enter your name: ")
        password = input("Enter your password: ")
    
        if name in registered_users and registered_users[name]["password"] == password:
            print("Login successful!")
            take_quiz()
        else:
            print("Invalid name or password. Please try again.")
            
        choice =input("Do you want to login another student? (yes/no):") 
        if choice.lower()!="yes":
            break  
        # login()

def take_quiz():
    global participants
    participants=[]
    num_participants = int(input("Enter the number of participants: "))
    
    for i in range(num_participants):
        while True:
            name = input(f"Enter participant {i+1}'s name: ")
            if name in registered_users:
                participants.append(name)
                break
            else:
                print("student not registered")
        
    ask_questions()
    display_results()
    participants=[]
    
    # Store quiz results
    # for participant in participants:
    #     participant_scores[participant] = registered_users[participant]["score"]

def ask_questions():
    for participant in participants:
        score = 0
        print(f"\n{participant}'s turn:")
        for question in quiz_questions:
            answer = input(question["question"] + " ")
            if answer.lower() == question["answer"].lower():
                score += 1
        registered_users[participant]["score"] = score
        print(f"{participant}'s score: {score}")

def display_results():
    print("\nQuiz Results:")
    # for participant, score in participant_scores.items():
    for participant in participants:
        print(f"{participant}: {registered_users[participant]['score']}")

    if participants:
        winner = max(participants, key=lambda x:registered_users[x]["score"])
        print(f"\nThe winner is {winner} with a score of {participant_scores[winner]}")

def admin_dashboard():
    while True:
        print("\nAdmin Dashboard")
        print("1. View Registered Students")
        print("2. Delete Student")
        print("3. View Quiz Results")
        print("4. View Student Scores")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            print("\nRegistered Students:")
            for name, data in registered_users.items():
                print(f"Name: {name}, Email: {data['email']}")
                
        elif choice == "2":
            name = input("Enter student name to delete: ")
            if name in registered_users:
                del registered_users[name]
                print("Student deleted successfully!")
            else:
                print("Student not found.")
                
        elif choice == "3":
            print("\nQuiz Results:")
            for participant, score in participant_scores.items():
                print(f"{participant}: {score}")
                
        elif choice == "4":
            print("\nStudent Scores:")
            for participant, score in participant_scores.items():
                print(f"{participant}: {score}")
                
        elif choice == "5":
            main()
        else:
            print("Invalid choice. Please try again.")

def main():
    while True:
        print("1. Register")
        print("2. Login")
        print("3. Admin Dashboard")
        print("4. Quit")
        choice = input("Enter your choice: ")
        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            admin_dashboard()
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
