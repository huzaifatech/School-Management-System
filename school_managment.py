ALL_students = {
    "001": {
      "Information":{
         "name" :"Hamza",
         "Department": "Software Engineering",  
         "Age":"19"},
      "password":"123",
       "marks": {
        "Applied Physics":{"score": "70", "status": "pass"},
        "Mathematics":{"score": "80", "status": "pass"},
        "Programming Fundamental":{"score": "60", "status": "pass"},
        "AICT": {"score": "70", "status": "pass"}
       },
      "attendence":"present, "
        },
        
    
    "002":{
      "Information":{
          "name" :"Araiz",
          "Department":"Software Engineering",
          "Age": "19"},
      "password":"456",
        "marks": {
        "Applied Physics":{"score": "85", "status": "pass"},
        "Mathematics":{"score": "70", "status": "pass"},
        "Programming Fundamental":{"score": "75", "status": "pass"},
        "AICT": {"score": "74", "status": "pass"}
        
        },
      "attendence":"present,"
       },
    "003":{
      "Information":{
         "name" :"Alwaaz",
         "Department":"Software Engineering",
         "Age": "18"},
      "password":"789",
        "marks": {
        "Applied Physics":{"score": "76", "status": "pass"},
        "Mathematics":{"score": "74", "status": "pass"},
        "Programming Fundamental":{"score": "71", "status": "pass"},
        "AICT": {"score": "64", "status": "pass"}
        
        },
      "attendence":"present, "
       },

    "004":{
      "Information":{
         "name" :"huzaifa",
         "Department":"Software Engineering",
         "Age": "18"},
      "password":"963",
        "marks": {
        "Applied Physics":{"score": "74", "status": "pass"},
        "Mathematics":{"score": "95", "status": "pass"},
        "Programming Fundamental":{"score": "71", "status": "pass"},
        "AICT": {"score": "65", "status": "pass"}
        
        },
      "attendence":"present, "
       },
     
     "005":{
      "Information":{
         "name" :"Abbaas",
         "Department":"Software Engineering",
         "Age": "18"},
      "password":"852",
        "marks": {
        "Applied Physics":{"score": "72", "status": "pass"},
        "Mathematics":{"score": "73", "status": "pass"},
        "Programming Fundamental":{"score": "64", "status": "pass"},
        "AICT": {"score": "66", "status": "pass"}
        },
      "attendence":"absent,"
       },
     "006":{
      "Information":{
         "name" :"Abeer",
         "Department":"Software Engineering",
         "Age": "19"},
      "password":"741",
        "marks": {
        "Applied Physics":{"score": "78", "status": "pass"},
        "Mathematics":{"score": "77", "status": "pass"},
        "Programming Fundamental":{"score": "66", "status": "pass"},
        "AICT": {"score": "84", "status": "pass"} 
        },
      "attendence":"absent,"
       }

}
# Teachers Data
ALL_Teachers = {
    "T1": {
       "name" :" Miss Saba",
       "password":"123",
       "subject":"AICT",
       "attendence":"absent, "
       },
    "T2":{
       "name" :"Sir Ahnaf",
       "password":"456",
       "subject":"Applied Physics",
       "attendence":"present, "
       },
    "T3":{
       "name" :"Sir Azhar",
       "password":"789",
       "subject":"Programming Fundamental",       
       "attendence":"present,"
       },
    "T4":{
       "name" :"Sir faraz",
       "password":"896",
       "subject":"Mathematics",       
       "attendence":"absent, "
       }    
}
#  Admin
Admin= {
      "Admin":{
         "name":"Sir Adnan",
         "password":"Admin123"
      }
}

all_users = {}
all_users.update(ALL_students)
all_users.update(ALL_Teachers)
all_users.update(Admin)
login_user_data = None
login_user_id = None

# Login System
while True:
    print("---- Login----")
    while True:
        
        input_id = input("Enter your User ID: ").capitalize()
            
        if input_id in all_users:
            
            user_data = all_users[input_id]
                    
            input_password = input("Enter Your Password: ").capitalize()
        
            if input_password == user_data['password']:
                if input_id in ALL_students:
                    print("Successfully Login Welcome", user_data['Information']['name'],"\n")
                elif input_id in ALL_Teachers:
                    print("Successfully Login Welcome", user_data['name'],"\n")
                elif input_id in Admin:
                    print("Successfully Login Welcome", user_data['name'],"\n")
                else:
                    print("Successfully Login Welcome\n")
                    
                login_user_data = user_data
                login_user_id = input_id
                
                break  
            
            else:
                print("Wrong password. Please try again.")
                    
        else:
            print("User ID not found. Please try again.")

        print("---")

    # Attendance
    def mark_attendance(user_type, user_id):
        if user_type == "student":
            if user_id in ALL_students:
                print("Mark attendance for student: " , ALL_students[user_id]['Information']['name'])
                choice = input("Enter 1 for Present, 2 for Absent: ")
            
                current_attendance = ALL_students[user_id]['attendence']
                
                if choice == "1":
                    if current_attendance == " " or current_attendance == "":
                        ALL_students[user_id]['attendence'] = "Present"
                    else:
                        ALL_students[user_id]['attendence'] = current_attendance , ", Present"
                    print("Attendance added as Present student " , ALL_students[user_id]['Information']['name'])
                    
                elif choice == "2":
                    if current_attendance == " " or current_attendance == "":
                        ALL_students[user_id]['attendence'] = "Absent"
                    else:
                        ALL_students[user_id]['attendence'] = current_attendance , ", Absent"
                    print("Attendance added as Absent student " , ALL_students[user_id]['Information']['name'])
                else:
                    print("Wrong choice, Please enter 1 or 2.")
            else:
                print("Student ID not found")
        
        elif user_type == "teacher":
            if user_id in ALL_Teachers:
                print("Mark attendance for teacher: " , ALL_Teachers[user_id]['name'])
                choice = input("Enter 1 for Present, 2 for Absent: ")
                current_attendance = ALL_Teachers[user_id]['attendence']
                
                if choice == "1":
                    if current_attendance == " " or current_attendance == "":
                        ALL_Teachers[user_id]['attendence'] = "Present"
                    else:
                        ALL_Teachers[user_id]['attendence'] = current_attendance + ", Present"
                    print("Attendance added as Present teacher " , ALL_Teachers[user_id]['name'])
                    
                elif choice == "2":
                    if current_attendance == " " or current_attendance == "":
                        ALL_Teachers[user_id]['attendence'] = "Absent"
                    else:
                        ALL_Teachers[user_id]['attendence'] = current_attendance , ", Absent"
                    print("Attendance added as Absent teacher " , ALL_Teachers[user_id]['name'])
                else:
                    print("Wrong choice! Please enter 1 or 2.")
            else:
                print("Teacher ID not found!")

    #  Checking Grade
    def grade(marks):
        marks = int(marks)
        if marks >= 50:
            return "Pass"
        else:
            return "Fail"


# add marks
    def add_marks():
        student_id = input("Enter Student ID: ")
        
        if student_id in ALL_students:
            student_name = ALL_students[student_id]['Information']['name']
            print("Current marks for " + student_name + ":")
            
            for subject, data in ALL_students[student_id]['marks'].items():
                print(subject + ": " + data['score'] + " (" + data['status'] + ")") 
            
            teacher_subject = login_user_data['subject']
            
            subject = input("Enter subject: ")
            
            if subject != teacher_subject:
                print("Invalid subject! You can only update " + teacher_subject)
                return
            
            if subject in ALL_students[student_id]['marks']:
                new_marks = input("Enter new marks for " + subject + ": ")
                
                ALL_students[student_id]['marks'][subject]['score'] = new_marks  
                ALL_students[student_id]['marks'][subject]['status'] = grade(new_marks)
                grade_status = grade(new_marks)
                
                print("Marks updated " + subject + ": " + new_marks + " (" + grade_status + ")")
            else:
                print("Invalid subject")
        else:
            print("Student ID not found")
            
    # Checking System 
    if login_user_id in Admin:
        while True:
            print("\n1:All data\n","2:Teachers data\n","3:Students data\n","4:Mark Attendance\n","5:Logout")       
            data=input("Enter which information you want to see: ").capitalize()
            
            if data == "1":
                print("---- Your Information ----")   #admin data
                print("name:",login_user_data['name'],"\n","password:",login_user_data['password'],"\n")

                print("---- Teachers Information ----")  #teachers data
                for teacher_id, teacher_data in ALL_Teachers.items():
                    print("Teacher:" ,teacher_id,"\n","name:",teacher_data['name'],"\n","password:",teacher_data['password'],"\n",
                        "subject:",teacher_data['subject'],"\n","attendence:",teacher_data['attendence'],"\n")
                
                print("---- students Information ----")    # students data
                for student_id, student_data in ALL_students.items():
                    print("Student ID:",student_id,"\n","Name:",student_data['Information']['name'],"\n","Department:",
                    student_data["Information"]['Department'],"\n","Age:",student_data["Information"]['Age'],"\n","password:",
                    student_data['password'],"\n","Marks:","\n","Applied Physics:",student_data['marks']['Applied Physics'],"\n","Mathematics:",student_data['marks']['Mathematics'],
                    "\n","Programming Fundamental:",student_data['marks']['Programming Fundamental'] ,"\n","AICT:",student_data["marks"]["AICT"],"\n"
                    "Attendence:",student_data['attendence'],"\n","-------")  
            
            elif data == "2":
                print("---- Teachers Information ----")  #teachers data
                for teacher_id, teacher_data in ALL_Teachers.items():
                    print("Teacher:" ,teacher_id,"\n","name:",teacher_data['name'],"\n","password:",teacher_data['password'],"\n",
                        "subject:",teacher_data['subject'],"\n","attendence:",teacher_data['attendence'],"\n","-------")
            
            elif data == "3":
                print("---- students Information ----")    # students data
                for student_id, student_data in ALL_students.items():
                    print("Student ID:",student_id,"\n","Name:",student_data['Information']['name'],"\n","Department:",
                    student_data["Information"]['Department'],"\n","Age:",student_data["Information"]['Age'],"\n","password:",
                    student_data['password'],"\n","Marks:","\n","Applied Physics:",student_data['marks']['Applied Physics'],"\n","Mathematics:",student_data['marks']['Mathematics'],
                    "\n","Programming Fundamental:",student_data['marks']['Programming Fundamental'] ,"\n","AICT:",student_data["marks"]["AICT"],"\n"
                    "Attendence:",student_data['attendence'],"\n","-------") 
            
            elif data == "4":
                print("1:Mark Student Attendance:","\n2:Mark Teacher Attendance:")
                choice = input("Enter your choice: ")
                if choice == "1":
                    student_id = input("Enter Student ID to mark attendance: ")
                    
                    mark_attendance("student", student_id)
                elif choice == "2":
                    teacher_id = input("Enter Teacher ID to mark attendance: ").capitalize()
                    mark_attendance("teacher", teacher_id)
                else:
                    print("Invalid choice!")


            elif data == "5":
                print("Logging out...")
                break
            else:
                print("type number,try again.")


    elif login_user_id in ALL_Teachers:
        while True:
            print("\n1:My data\n", "2:Students data\n", "3:Both\n", "4:Mark Attendance\n", "5:update marks\n", "6:Logout") 
            data_t=input("Enter which information you want to see: ").capitalize()
        
            if data_t == "1":        
                print("---- Your Information ----")  # Teacher data
                print("name:",login_user_data['name'],"\n","password:",login_user_data['password'],
                "\n","subject:",login_user_data['subject'],"\n","attendence:",login_user_data['attendence'],"\n")
            
            elif data_t == "2":
                print("---- students Information ----")    # students data
                for student_id, student_data in ALL_students.items():
                    print("Student ID:",student_id,"\n","Name:",student_data['Information']['name'],"\n","Department:",
                    student_data["Information"]['Department'],"\n","Age:",student_data["Information"]['Age'],"\n","password:",
                    student_data['password'],"\n","Marks:","\n","Applied Physics:",student_data['marks']['Applied Physics'],"\n","Mathematics:",student_data['marks']['Mathematics'],
                    "\n","Programming Fundamental:",student_data['marks']['Programming Fundamental'] ,"\n","AICT:",student_data["marks"]["AICT"],"\n"
                    "Attendence:",student_data['attendence'],"\n","-------")  
            
            elif data_t == "3":
                print("---- Your Information ----") # Teacher Information
                print("name:",login_user_data['name'],"\n","password:",login_user_data['password'],
                "\n","subject:",login_user_data['subject'],"\n","attendence:",login_user_data['attendence'],"\n")
                
                print("---- students Information ----")    # students data
                for student_id, student_data in ALL_students.items():
                    print("Student ID:",student_id,"\n","Name:",student_data['Information']['name'],"\n","Department:",
                    student_data["Information"]['Department'],"\n","Age:",student_data["Information"]['Age'],"\n","password:",
                    student_data['password'],"\n","Marks:","\n","Applied Physics:",student_data['marks']['Applied Physics'],"\n","Mathematics:",student_data['marks']['Mathematics'],
                    "\n","Programming Fundamental:",student_data['marks']['Programming Fundamental'] ,"\n","AICT:",student_data["marks"]["AICT"],"\n"
                    "Attendence:",student_data['attendence'],"\n","-------")  
            
            elif data_t == "4":
                student_id = input("Enter Student ID to mark attendance: ")
                mark_attendance("student", student_id)

            elif data_t == "5":
                add_marks()

            elif data_t == "6":
                print("Logging out...")
                break
            else:
                print("type number,try again.")


    elif login_user_id in ALL_students:
        while True:
            print("1:Information\n","2:Marks\n","3:Attendence\n","4:All\n","5:Logout")
            data_s=input("Enter which information you want to see: ").capitalize()

            if data_s == "1":
                print("--- Your Information---")    # Information
                print("ID:", login_user_id,"\n","Name:","\n",login_user_data['Information']['name'],"\n",
                "Department:", login_user_data['Information']['Department'],"\n",
                "Age:", login_user_data['Information']['Age'])
            
            elif data_s == "2":
                print("--- Your Marks ---")     # Marks
                for subject, mark in login_user_data['marks'].items():
                    print(subject , mark)
            
            elif data_s == "3":
                print("--- Your Attendance ---")      # Attendence
                print("Attendence:", login_user_data['attendence'])
                
            elif data_s == "4":
                print("--- All Your Information ---")  # Information
                print("ID:", login_user_id,"\n","Name:","\n",login_user_data['Information']['name'],"\n",
                "Department:", login_user_data['Information']['Department'],"\n",
                "Age:", login_user_data['Information']['Age'])
                
                print("--- Your Marks ---")   # Marks
                for subject, mark in login_user_data['marks'].items():
                    print(subject,":", mark)

                print("--- Your Attendance ---")    # Attendence
                print("Attendence:", login_user_data['attendence'])
            
            elif data_s == "5":
                print("Logging out...")
                break
            else:
                print("type number,try again.")
    continue