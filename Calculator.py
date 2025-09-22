class Calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def calculate(self,operator):
        operations={
            '+':lambda:self.a + self.b,
            '-':lambda:self.a - self.b,
            '*':lambda:self.a * self.b,
            '**':lambda:self.a ** self.b,
            '%':lambda:self.a % self.b if self.b!=0 else 'Cannot divide with zero',
            '/':lambda:self.a / self.b if self.b!=0 else 'Cannot divide with zero',
            '//':lambda:self.a // self.b if self.b!=0 else 'Cannot divide with zero'
        }
        if operator not in operations:
            return f"❌ Invalid Operator :- {operator} ,  Please enter any of these {list(operations.keys())}"
        return operations[operator]()

# Takes input from user and checks its a number or not
def get_number(prompt):
    while True:
        userinput=input(prompt)
        try:
            if '.' in userinput:
                return float(userinput)
            else :
                return int(userinput)
        except ValueError:
            print(f"❌ Invalid Input , please enter a number like (1,2 or 1.2,3.2) ")

def main():
    print("Welcome To The Calculator 🧮")
    print("Supported operators are '+,-,*,**,/,//,%' ")

    while True:
        a=get_number("Enter the first number : ")
        b=get_number("Enter the second number : ")

        operator=input('Enter the operator : (+,-,*,**,/,//,%) : ')
        calc=Calculator(a,b)

        result=calc.calculate(operator)

        # Format Result If it is float but has no decimal point part , show as int

        if isinstance(result,float) and result.is_integer():
            if isinstance(a,int) and isinstance(b,int):
                result = int(result)
        
        print('Result :',result)

        Continue=input("Do You Want To Perform Another Calculation ? (Yes/No)").strip().lower()
        if Continue not in ['Yes','y']:
            print("Exiting The Calculator 😊 Bye ! Have a Good Day .")
            break

if __name__=='__main__':
    main() 

    


