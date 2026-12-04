import pymysql


def connect_to_db():
  
    try:
        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="expense",
        )
        if(conn):
           print("Connected to database successfully!!!!")
           return conn
    except pymysql.MySQLError as err:
        print("Database error:", err)



conn = connect_to_db()

def addExpense():
    id = int(input("Enter expense id: "))
    title = input("Enter your expense title: ")
    price = float(input("Enter your expense price : "))
    
    query = f"INSERT INTO kharcha(id,title,price) VALUES ({id},'{title}',{price});"
    pointer = conn.cursor()
    pointer.execute(query)
    conn.commit() 
    pointer.close()
    conn.close()
    print("Expense added in database successfully!!!!")
    



# addExpense()

def removeExpense():
    pass




def updateExpense():
     pass
 
 
 
 

def display():
    pointer = conn.cursor()
    pointer.execute("SELECT * FROM kharcha;")
    data = pointer.fetchall()
    print("==================================")
    for t in data :
        id = t[0]
        title = t[1]
        price = t[2]
        print("---------------------")
        print("ID   : ",id)
        print("TITLE: ",title)
        print("PRICE: ",price)
        print("---------------------")  
    print("==================================")
    



display()




def savings():
    salary = float(input("Enter your salary : "))
    expense = 0
    for p in data:
        expense = expense + p[0]
        
    saving = salary - expense
    print("============================")
    print("Salary : ",salary)
    print("Expense: ",expense)
    print("Savings: ",saving)
    print("============================")
    
    
# savings()

