import pandas as pd
import matplotlib.pyplot as plt

def main_menu():
    flag = True

    while flag:

        print("#################################################")
        print("############## Versere Cars Sales ##############")
        print("#################################################")
        print("")
        print("########### Please select an option #############")
        print("### 1. Car Sales Analysis")
        print("### 2. Car Sales Graph")
        print("### 3. Car Sales Analysis")
        print("### 4. Salesperson Sales Graph")

        choice = input('Enter your number selection here: ')

        try:
            int(choice)
        except:
            print("Sorry, you did not enter a valid option")
            flag = True
        else:    
            print('Choice accepted!')
            flag = False

    return choice

def total_menu ():
    flag = True

    while flag:

        print("#################################################")
        print("############## Total Sales ##############")
        print("#################################################")
        print("")
        print("########### Please select an option #############")
        print("### 1. All sales by model")   
        print("### 2. Custom selection") 

        choice = input('Enter your number selection here: ')

        try:
            int(choice)
        except:
            print("Sorry, you did not enter a valid option")
            flag = True
        else:    
            print('Choice accepted!')
            flag = False

    return choice      

def convert_total_menu_coice(total_menu_choice):
    
    if total_menu_choice == "1":
        total_choice = "All"
    else:
        total_choice = "Model"  
    
    return total_choice

def get_total_data(total_choice):

    df = pd.read_csv("Task4a_data.csv")

    if total_choice == "All":
        extract = df.groupby(['Date','Car Model'], sort=True)['Value'].sum()
        total = df['Value'].sum()
        print("The total value of sales for your selection is {}".format(total))
        return extract


    while True:
        print("########### Please select a model #############")
        print("### 1. Ranger")
        print("### 2. Model D Premium Plus")
        print("### 3. Compass")
        print("### 4. Mercury")
        print("### 5. Outback")

        choice = input("Enter your number selection here: ")

        try:
            choice = int(choice)
            print("Choice accepted!")
            break
        except:
            print("Sorry, you did not enter a valid option")

    models = ["Ranger", "Model D Premium Plus", "Compass", "Mercury", "Outback"]
    custom_choice = models[choice - 1]


    while True:
        print("########### Please select an option #############")
        print("### 1. New")
        print("### 2. Used")
        print("### 3. Both")

        nu = input("Enter your number selection here: ")

        try:
            nu = int(nu)
            print("Choice accepted!")
            break
        except:
            print("Sorry, you did not enter a valid option")

 
    if nu == 1:
        extract = df.loc[(df['Car Model'] == custom_choice) & (df['New/Used'] == "New")]
    elif nu == 2:
        extract = df.loc[(df['Car Model'] == custom_choice) & (df['New/Used'] == "Used")]
    else:
        extract = df.loc[df['Car Model'] == custom_choice]
        total = extract['Value'].sum()
        print("The total value of sales for your selection is {}".format(total))
        return extract
    
    df = pd.read_csv("Task4a_data.csv")

    if total_choice == "All":
        extract = df.groupby(['Date','Car Model'], sort=True)['Value'].sum()
        total = df['Value'].sum()
        print("The total value of sales for your selection is {}".format(total))

    else:
        flag = True

        while flag:

            print("########### Please select a model #############")
            print("### 1. Ranger")
            print("### 2. Model D Premium Plus")
            print("### 3. Compass")
            print("### 4. Mercury")
            print("### 5. Outback")
            
            choice = input('Enter your number selection here: ')

            try:
                int(choice)
            except:
                print("Sorry, you did not enter a valid option")
                flag = True
            else:    
                print('Choice accepted!')
                choice = int(choice)
                flag = False

        models = ["Ranger", "Model D Premium Plus", "Compass", "Mercury", "Outback"]   

        custom_choice = models[choice -1]
        while flag:

            print("########### Please select a option #############")
            print("### 1. New")
            print("### 2. Used")
            print("### 3. Both")

            
            choice = input('Enter your number selection here: ')
            try:
                int(choice)
            except:
                print("Sorry, you did not enter a valid option")
                flag = True
            else:    
                print('Choice accepted!')
                NU_choice_num = int(choice)
                flag = False

            if NU_choice_num == 1:
                nu_choice = "New"
                extract = df.loc[(df['Car Model'] == custom_choice) & (df['New/Used'] == nu_choice)]
                total = extract['Value'].sum()
                print("The total value of sales for your selection is {}".format(total))
                return extract

            elif NU_choice_num == 2:
                nu_choice = "Used"
                extract = df.loc[(df['Car Model'] == custom_choice) & (df['New/Used'] == nu_choice)]
                total = extract['Value'].sum()
                print("The total value of sales for your selection is {}".format(total))
                return extract

            else:
                extract = df.loc[df['Car Model'] == custom_choice]
                total = extract['Value'].sum()
                print("The total value of sales for your selection is {}".format(total))
                return extract

def overall_sales_graph():

    """
    This function calculates overall sales in graphical form
    """
    df = pd.read_csv("Task4a_data.csv")
    print("########### Please select an option #############")
    print("### 1. All")
    print("### 2. Custom Selection")
    custom_choice = int(input("Enter Choice: "))
    if custom_choice == 1:
        print("########### Please select an option #############")
        print("### 1. New")
        print("### 2. Used")
        print("### 3. Both")
        choice = int(input("Enter Choice: "))
        if choice == 1:
            extract = df.loc[(df['New/Used'] == "New")]
            plt.title("Overall sales graph - New Cars:")
            x = df['Car Model']
            y = df["Value"]
            plt.bar(x,y)
            plt.show()
        elif choice == 2:
            extract = df.loc[(df['New/Used'] == "Used")]
            plt.title("Overall sales graph - Used Cars:")
            x = df['Car Model']
            y = df["Value"]
            plt.bar(x,y)
            plt.show()
        else: 
            extract = df.groupby(['Date','Car Model'], sort=True)['Value'].sum()
            total = df['Value'].sum()
            print("The total value of sales is {}".format(total))
            plt.title("Overall sales graph:")
            x = df['Car Model']
            y = df["Value"]
            plt.bar(x,y)
            plt.show()
    elif custom_choice == 2:
        print("########### Please select a model #############")
        print("### 1. Ranger")
        print("### 2. Model D Premium Plus")
        print("### 3. Compass")
        print("### 4. Mercury")
        print("### 5. Outback")
            
        choice = input('Enter your number selection here: ')

        try:
            int(choice)
        except:
            print("Sorry, you did not enter a valid option")
            flag = True
        else:    
            print('Choice accepted!')
            choice = int(choice)
            flag = False

        models = ["Ranger", "Model D Premium Plus", "Compass", "Mercury", "Outback"]   

        custom_choice = models[choice -1]

        print("########### Please select an option #############")
        print("### 1. New")
        print("### 2. Used")
        print("### 3. Both")
        choice = int(input("Enter Choice: "))
        if choice == 1:
            extract = df.loc[(df['Car Model'] == custom_choice) & (df['New/Used'] == "New")]
            plt.title("Overall sales graph - New Cars:")
            x = df['Car Model']
            y = df["Value"]
            plt.bar(x,y)
            plt.show()
        elif choice == 2:
            extract = df.loc[(df['Car Model'] == custom_choice) & (df['New/Used'] == "Used")]
            plt.title("Overall sales graph - Used Cars:")
            x = df['Car Model']
            y = df["Value"]
            plt.bar(x,y)
            plt.show()
        else: 
            extract = df.loc[(df['Car Model'] == custom_choice)]
            total = df['Value'].sum()
            print("The total value of sales is {}".format(total))
            plt.title("Overall sales graph:")
            x = df['Car Model']
            y = df["Value"]
            plt.bar(x,y)
            plt.show()


  


  

def sales_person_data():
        df = pd.read_csv("Task4a_data.csv")
        print("########### Please select an option #############")
        print("")
        total_choice = int(input("Enter Choice: "))
        if total_choice == 1:
            extract = df.groupby(['Date','Car Model','Salesperson'], sort=True)
            total = df['Value'].sum()
            print("The total value of sales for your selection is {}".format(total))
            return extract

main_menu_choice = main_menu()

if main_menu_choice == "1":
    total_menu_choice = total_menu()
    total_choice = convert_total_menu_coice(total_menu_choice)
    print(get_total_data(total_choice))

elif main_menu_choice == "2":
    overall_sales_graph()

else:
    print("This section is under construction")
