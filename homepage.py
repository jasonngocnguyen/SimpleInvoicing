def homepage():
    while True:
        print("""
             
        1. Create Invoice
        2. View all Invoices
        3. View Overdue Invoice        
                    """)

        choice = input("Please chose one of the options above:")

        #menu of different functions
        if choice == 1:
            #go to createinvoice()
            pass
        if choice == 2:
            #go to viewinvoice()
            pass
        if choice == 3:
            #go to overdueinvoice()
            pass
        else:
            print("Invalid input")
