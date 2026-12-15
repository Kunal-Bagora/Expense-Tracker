from pathlib import Path
import json
from datetime import date



class Expense:
    def __init__(self):
        self.database='expense_data.json'
        self.data=[]

        try:
            if Path(self.database).exists():
                with open(self.database,'r') as fs:
                    content= fs.read().strip()
                    if content:
                        self.data=json.loads(content)
                    else:
                        self.data=[]
            else:
                print("File doesn't exist")
        except json.JSONDecodeError:
            print("Corrupted JSON File\n")

    
    def __update(self):
        with open(self.database,'w') as fs:
            json.dump(self.data,fs)



    def __id(self):
        if not self.data:
            return 1
        else:
            return max(i['Id'] for i in self.data) + 1
        
        
    @staticmethod
    def __check(amount,category,date):
        valid=True
        if amount<=0:
            print("Amount can not be zero and negative")
            valid=False
        if category =="":
            print("Category can not be empty")
            valid=False

        


        return valid
    
    def get_date(self):
        while True:
            try:
                user_date=input("Enter date(YYYY-MM-DD)").strip()
                year, month, day = map(int, user_date.split("-"))
                valid_date=date(year, month, day)
                return str(valid_date)
            except ValueError:
                print("Invalid Date")
    
    
    def message(self,message):
        while True:
            try:
                response=int(input(message))
                return response
            except ValueError:
                print("Invalid Input")


    def prints(self,*args):
        for i in args:
            print(i)


            

    def addexp(self):
        try:
            id=self.__id()
            amount=int(input("Enter amount"))
            category=input("Enter Category").strip().lower()
            date=self.get_date()
            valid=self.__check(amount,category,date)

            if valid:
                self.data.append({'Id':id, 'Amount':amount, 'Category':category, 'Date':date})
                self.__update()
                print("Expense added successfully")
        except ValueError:
            print("Invalid Input")
        
    def view(self):
        msg1="Press 1 to view all Expense"
        msg2="Press 2 to view Between Dates"
        self.prints(msg1,msg2)

        msg="What you want to view"
        response=self.message(msg)
        if response==1:
            for Expense in self.data:
                print(f"""
                ID       : {Expense['Id']}
                Amount   : ₹{Expense['Amount']}
                Category : {Expense['Category']}
                Date     : {Expense['Date']}
                \n""")
        if response==2:
            start_date=self.get_date()
            end_date=self.get_date()

            for Expense in self.data:
                if start_date <= Expense['Date'] <= end_date:
                    print(f"""
                    ID       : {Expense['Id']}
                    Amount   : ₹{Expense['Amount']}
                    Category : {Expense['Category']}
                    Date     : {Expense['Date']}
                    \n""")




    def updateexp(self):
        msg1="Press 1 to change Amount"
        msg2="Press 2 to change Category"
        msg3="Press 3 to change Date"
        self.prints(msg1,msg2,msg3)

        msg="What you want to change"
        response=self.message(msg)
        self.view()
        id=int(input("Enter id"))

        record= None
        for i in self.data:
            if i['Id']==id:
                record=i
                break

        if not record:
            print("Id not found")
            return


        if response==1:
            new_amount=int(input("Enter new amount").strip())
            valid=self.__check(amount=new_amount,category=record['Category'],date=record['Date'])

            if valid:
                record['Amount']=new_amount
                self.__update()
                print("Amount updated Successfully")

        elif response==2:
            new_category=input("Enter new category").strip().lower()
            valid=self.__check(amount=record['Amount'],category=new_category,date=record['Date'])

            if valid:
                record['Category']=new_category
                self.__update()
                print("Category updated Successfully")             

        elif response==3:
            new_date=self.get_date()
            valid=self.__check(amount=record["Amount"],category=record['Category'],date=new_date)

            if valid:
                record['Date']=new_date
                self.__update()
                print("Date updated Successfully")


    def insights(self):
        total_category={}
        for i in self.data:
            cate= i['Category']
            amount=i['Amount']

            if cate in total_category:
                total_category[cate]+=amount
            else:
                total_category[cate]=amount  

      
        msg1="Press 1 for Total Expense"
        msg2="Press 2 for Category Wise Expense"
        msg3="Press 3 to find Highest Expense"
        self.prints(msg1,msg2,msg3)

        msg="What you want to do"
        response=self.message(msg)

        if response==1:
            total=sum(i['Amount'] for i in self.data)
            print(f'Your Total Expense are: {total}')
        
        elif response==2:
            for i, j in total_category.items():
                print(f"{i} : ₹{j}")
        
        elif response==3:
            highest_cate=max(total_category,key=total_category.get)
            highest_amount=max(total_category.values())
            print(f'Your highest expense category is"{highest_cate}" with amount ₹{highest_amount}')



    def delexp(self):
        self.view()
        msg="Which id you want to delete"
        response=self.message(msg)
        found=False
        for i in self.data.copy():
            if i['Id']==response:
                self.data.remove(i)
                found=True
                break
        if not found:
            print("id doesn't found")
        self.__update()

    def start(self):
        while True:
            msg1="Press 1 to Add Expense"
            msg2="Press 2 to View All Expense"
            msg3="Press 3 to Update Expense"
            msg4="Press 4 to Delete Expense"
            msg5="Press 5 to get Insights"
            msg6="Press 6 to Exit"
            self.prints(msg1,msg2,msg3,msg4,msg5,msg6)

            msg="What you want to do: "
            try:
                response=self.message(msg)
            except ValueError:
                print("\nEnter valid no.\n")
                continue

            if response==1:
                self.addexp()
            elif response==2:
                self.view()
            elif response==3:
                self.updateexp()
            elif response==4:
                self.delexp()
            elif response==5:
                self.insights()
            elif response==6:
                print("Exiting Expense Tracker")
                break
            else:
                print("Invalid Choice")

user=Expense()
user.start()