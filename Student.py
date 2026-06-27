import sqlite3
while True:
    print("Student Management System")
    print("___________________________")
    print("0, Create the table")
    print(" 1 ,Add the Student Details")
    print(" 2 ,View Student Details")
    print(" 3 ,Search Student Details")
    print(" 4 ,Update student record")
    print(" 5 ,Delete the student Record ")
    print("6  ,Exit")

    choice=int(input("Enter the Choice"))

    if choice==0:
        try:
            import sqlite3
            conn = sqlite3.connect("Student.db")
            cursor = conn.cursor()
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS Student(
                     Sname TEXT,
                    course TEXT,
                    Fees INTEGER
            )
            """)
            conn.commit()
            conn.close()
            print("Table Created Successfully")
        except Exception as e:
            print("Error",e)
     
    if choice==1:
        try:
            import sqlite3
            conn=sqlite3.connect('Student.db')
            cursor=conn.cursor()
            Sname=input("Enter the Student name:")
            course=input("Enter the course:")
            Fees=int(input("Enter the Fess:"))
            cursor.execute(
                """
                INSERT INTO Student(Sname,course,Fees)values(?,?,?)
                """,
                (Sname,course,Fees)

                )
            conn.commit()
            conn.close()
        except Exception as e:
            print("Error",e)
    
    elif choice==2:
        try:
            import sqlite3
            conn=sqlite3.connect("Student.db")
            cursor=conn.cursor()
            cursor.execute("""
                SELECT * FROM Student
            """,)
            rows=cursor.fetchall()
            for row in rows:
                print("Student name is:",row[0])
                print("Student course is:",row[1])
                print("Student Fees is:",row[2])
                print()
                print()
            conn.close()
        except Exception as e:
            print("Error",e)
    
    elif choice==3:
       try:
            import sqlite3
            conn=sqlite3.connect("Student.db")
            cursor=conn.cursor()
            value=input("Enter the name you want to see Details:")
            cursor.execute(
             """
               SELECT * FROM Student where sname=?
             """,
               (value,)
                       
                )
            rows=cursor.fetchall()
            for row in rows:
                print("Student name is:",row[0])
                print("Student course is:",row[1])
                print("Student Fees is:",row[2])
                print()
            conn.commit()
            conn.close()
       except Exception as e:
           print("Error",e)
    
    elif choice==4:
        try:
            import sqlite3
            conn=sqlite3.connect("Student.db")
            cursor=conn.cursor()
            value=input("Enter the name you want to change:")
            value1=input("Enter the column you want to change:")
            value2=input("Enter the value to set:")
            query=f"update Student set {value1}=? where Sname =?"
            cursor.execute(query,(value2,value))
            conn.commit()
            conn.close()
        except Exception as e:
            print("Error",e)
    
    elif choice==5:
        try:
            import sqlite3
            conn=sqlite3.connect("Student.db")
            cursor=conn.cursor()
            value=input("Enter the name you want to delete:")
            cursor.execute(
                """
                    Delete from Student where Sname=?
                """,
                (value,)
            )
            conn.commit()
            conn.close()
        except Exception as e:
            print(e)
    elif choice==6:
        print("Thank you for visiting ")
        break

            

           

# conn=sqlite3.connect('Student.db')
# cursor=conn.cursor()
# cursor.execute("""
#     create table Student(Sname  text,course  text,Fees  integer)
# """)
# conn.commit()
# conn.close()

# #insert into table



#inserting the multiple data
# import sqlite3
# conn=sqlite3.connect("Student.db")
# cursor=conn.cursor()
# data=[
#     ("vijay","Java Full Stack",25000),
#     ("Chetan","Mern Stack Development",20000),
#     ("Abhilash","Analyst",15000),
    
# ]
# cursor.executemany(
#     "insert into Student(Sname,course,Fees)values(?,?,?)",
#                data
# )
# conn.commit()
# conn.close()

# #inserting more data
# import sqlite3
# conn=sqlite3.connect("Student.db")
# cursor=conn.cursor()
# data=[("Veeresh","Testing",9000),
#       ("Sanju","Mean Developer",5000),
#       ("Darshan","Data science",78000)
#       ]
# cursor.executemany(
#     "insert into Student(Sname,course,Fees)values(?,?,?)",
#     data
# )
# conn.commit()
# # conn.close()



# # #update data
# # import sqlite3
# # conn=sqlite3.connect("Student.db")
# # cursor=conn.cursor()
# # conn.execute("""
# #         update Student set fees=5500 
# #              where sname="vinay"
# # """)
# # conn.commit()
# # conn.close()



# #Delete data
# import sqlite3
# conn=sqlite3.connect("Student.db")
# Cursor=conn.cursor()
# Cursor.execute("""
#     Delete from Student where Sname='Veeresh'
# """)
# conn.commit()
# conn.close()


# #to fetch all the data from the student table

# import sqlite3
# conn=sqlite3.connect("Student.db")
# cursor=conn.cursor()
# cursor.execute("""
#         SELECT * FROM Student
# """)
# rows=cursor.fetchall()
# for row in rows:
#     print(row)

# conn.close()