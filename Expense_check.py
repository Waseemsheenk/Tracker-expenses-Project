#import the csv module
import csv
# import the os module to check the file path exist or not
import os
#Create a empty list
expenses_list = []


#import the date time module to check the date correct formate
from datetime import datetime
#create a user define function for add the expenses
def add_expense(Date, Category, Amount, Description):
        #create the expense dictionary with key Date,Category,Amount & description 
        #where the value user define
        expenses = {
            'Date': Date,
            'Category': Category,
            'Amount': Amount,
            'Description': Description
        }
        #append the created dictionary into empty list
        expenses_list.append(expenses)
        
        #once expenses append successfully show the statement
        print("Expense added successfully!")
        
        #print(expenses_list) 
        
        
        
        
#create a user define function for view the expenses        
def view_expenses():
    #Validate the data before displaying it
    #check the condition expense list available or not
    if not expenses_list:
        print("No expenses recorded! expenses_list")
        return
    #for loop execute in range of expense list length,use the nested loop
    for i in range(len(expenses_list)):
        #loop for keys 
        for k in expenses_list[i].keys():
            #check the condition if key value missing true or false
            if not expenses_list[i][k]:
                #show the statement missing key value
                print(f" Note : {i+1}st Entry, {k} entry value skip :",{k},"its incomplete" )
                print("Enter 5 option to exit the program!")
                return
    #loop for show the expense list        
    for s in expenses_list:
        print(s)
                
                
 
                    
#create a user define function for Track the budget        
def Track_budget():
    #user input budget amount entry
    budget_amount=float(input("Enter the budget amount : "))
    #another function to check the final budget amount balance or not
    def generate_summary():
        #take the variable expense amount as 0 initially
        expense_amount=0
        #loop in expense list length
        for i in range(len(expenses_list)):
            #after all expense add in expense amount
            expense_amount=expense_amount + expenses_list[i].get("Amount")
        #show the all expense amount total    
        print("Total amount expense :",expense_amount)
        #condition between expense amount and enter budget amount
        if expense_amount>budget_amount:
            print("You have exceeded your budget!")
        else:
            balance_amount=budget_amount - expense_amount 
            print(f" You have {balance_amount} left for the month")
    #function call        
    generate_summary() 
    
        
#create a user define function for save the expenses in csv file 
def Save_expenses():
    #file path variable csv file as string
    file_path="E:/expenses.csv"
    #check the condition in file path file exist
    if not os.path.exists(file_path):
        print(f"The file '{file_path}' not  exists.")  
        #csv file open as write mode   and  indicate the end of line 
        with open(file_path,'w',newline='') as file:
            # write the header list
            Header_name=["Date","Category","Amount","Description"]
            # creating a csv dict writer object
            writer=csv.DictWriter(file,fieldnames=Header_name)
            # Write the header row
            writer.writeheader()
            # Write all data rows from the list of dictionaries
            writer.writerows(expenses_list)
        print("Data successfully written to output.csv")
        
        file.close() 
    #condition is true mean file path exist and we can append the data in existing csv file
    elif  os.path.exists(file_path): 
        #Open the CSV file in append mode
        with open(file_path,mode='a',newline='') as file:
            Header_name=["Date","Category","Amount","Description"]
            # creating a csv dict writer object
            writer=csv.DictWriter(file,fieldnames=Header_name)
            #if  header row available then no need write the header row
            #Append multiple rows
            writer.writerows(expenses_list)  
        file.close()       
    
    
#create a user define function for load file to show the previous csv data       
def load_file():
    #file path variable as string
    file_path="E:/expenses.csv"
    #condition check file exist or not
    if os.path.exists(file_path):
        #file open in read mode
        with open(file_path,'r',newline='') as file:
            #loop for check the line in file
            for line in file:
                #show the all lines without whitespace and Splitting by a specific character
                print(line.strip().split(','))
                
                
#start the program as Choice add expenses,view expenses,Track Budget,
# & Save expenses ,exit the program                
def main_menu():
    #call the load_file function for show the expenses save in csv file if exist csv file
    load_file() 
    #Code block to be executed repeatedly
    while True:
        #Create a list that contains item choice statement
        list_of_expense=["1. Add Expense","2. View Expense","3. Track budget","4. Save expenses","5. Exit"]
        #create a "for" loop for execution in sequence to show the choice option 
        for i in list_of_expense:
            #Show the statement of list of expense contain
             print(i)
        #Choice should be integer type     
        choice=int(input("Choose an option: ")) 
        #if the press 1 mean choice 1 true
        if choice==1:
            #User input required for date entry
            Date=input("Enter date (YYYY-MM-DD): ")
            try:
                # Attempt to convert the string to a datetime object
                user_Date=datetime.strptime(Date, "%Y-%m-%d")
            #for error value invalid form & break the entry    
            except ValueError:
                print("Invalid date formate. Please use YYYY-MM-DD")
                break
            #user input for category
            Category = (input("Enter category: "))
            #user input for Amount
            Amount = float(input("Enter amount: "))
            #user input for Description
            Description = input("Write the Expense description: ") 
            #add expense call as four arguments pass
            add_expense(Date, Category,Amount,Description) 
        #user choice 2 mean this choice accept    
        elif choice==2:
            #call the view expenses function
            view_expenses()
        #user choice 3 mean this choice accept     
        elif choice==3:
            #call the Track budget function
            Track_budget()
        #user choice 4 mean this choice accept     
        elif choice==4: 
            #call the save expenses function 
            Save_expenses() 
        #user choice 4 mean this choice accept       
        elif choice==5:
            #for terminate the program and show the statement program exit
            print("Exiting the program.")
            break
        #if choice option not select correct then invalid option statement will appear 
        else:
            print("Invalid option, please try again.")
#call the start program            
main_menu()              
#end the program                
              