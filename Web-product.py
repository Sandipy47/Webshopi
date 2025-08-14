import re
from _datetime import datetime
import random


class Webshopi:
    def __init__(self):
        self.Username = input("Enter your username: ")
        self.Password = input("Enter your password: ")

        if self.Username == "Sany":
            print('Login successful')
        elif self.Password == "123":
            print('Login successful pass correctly')
        else:
            print('Login failed')


    # def Admin_login(self):
    #     Adminname = (input("Enter your name: "))
    #     Adminpassword = (input("Enter your password: "))
    #
    #     if Adminname == "Sandipy47":
    #         print(" Admin Login successful")
    #     elif Adminpassword == 123:
    #         print(" Admin pass correct")
    #     else:
    #         print('Admin login failed')


    def product(self):
        self.products = {
            'Computing & Productivity': {
                'Laptop': 12000,
                'Tablet': 5000,
                'Monitor': 2800,
                'Keyboard': 750,
                'Webcam': 600,
                'Router': 900,
                'External Hard Drive': 100
            },
            'Mobile & Communication': {
                'Smartphone': 8000,
                'Smart Watch': 2500,
                'E-reader': 1200
            },
            'Audio & Entertainment': {
                'Headphones': 300,
                'Bluetooth Speaker': 800,
                'Gaming Console': 4500,
                'VR Headset': 350,
                'Portable Projector': 200,
                'Digital Camera': 600
            },
            'Accessories & Peripherals': {
                'Wireless Mouse': 250,
                'Power Bank': 350,
                'Fitness Tracker': 350
            },
            'Stationary & Office Essentials': {
                'Notebook': 30,
                'Pen Set': 12,
                'Highlighters': 8,
                'Stapler': 7,
                'Sticky Notes': 3,
                'Calculator': 250,
                'Planner': 15,
                'Eraser': 1,
                'Pencil Case': 10,
                'Scissors': 6,
                'Correction Fluid': 4,
                'File Folders': 9,
                'Binder Clips': 3,
                'Drawing Pencils': 18,
                'Watercolors': 22,
                'Sketchbook': 14,
                'Desk Organizer': 20,
                'Whiteboard Markers': 11,
                'Paper Shredder': 50,
                'Envelope Set': 7
            },
            'Clothing & Apparel': {
                'T-shirt': 250,
                'Jeans': 650,
                'Jacket': 850,
                'Sweater': 500,
                'Hoodie': 450,
                'Dress': 700,
                'Skirt': 350,
                'Blouse': 400,
                'Shorts': 300,
                'Trousers': 550,
                'Socks': 80,
                'Underwear': 150,
                'Winter Coat': 120,
                'Scarf': 20,
                'Gloves': 180,
                'Formal Shirt': 600,
                'Suit': 250,
                'Tracksuit': 90,
                'Polo Shirt': 380,
                'Cardigan': 500
            },
            'Footwear': {
                'Sneakers': 750,
                'Boots': 1100,
                'Sandals': 400,
                'Flats': 500,
                'Heels': 800,
                'Formal Shoes': 950,
                'Running Shoes': 850,
                'Slippers': 200,
                'Loafers': 600,
                'Wedges': 650,
                'Pumps': 700,
                'Mocassins': 550,
                'Hiking Boots': 1300,
                'Flip-Flops': 150,
                'Espadrilles': 450,
                'Boat Shoes': 700,
                'Oxford Shoes': 1000,
                'Derby Shoes': 900,
                'Canvas Shoes': 350,
                'Court Shoes': 850
            },
            'Jewellery & Accessories': {
                'Necklace': 15000,
                'Earrings': 800,
                'Ring': 12000,
                'Bracelet': 90000,
                'Watch': 2000,
                'Pendant': 7500,
                'Cufflinks': 6000,
                'Brooch': 5000,
                'Anklet': 4000,
                'Choker': 10000,
                'Bangle': 8500,
                'Tiara': 2500,
                'Locket': 11000,
                'Pearl Necklace': 18000,
                'Stud Earrings': 4005,
                'Hoop Earrings': 65000,
                'Diamond Ring': 50000,
                'Gold Chain': 300000,
                'Charm Bracelet': 13000,
                'Wedding Band': 22000
            }
         }
        # put = input("Enter product name: ")
        # if put in self.products:
        #     for i in self.products[put]:
        #         print(i, self.products[put][i])

    def user_display_panel(self):
        print("\n")
        user_choice = input("\nListing the products(Category)? (Y/N): ").strip().lower()
        if user_choice == "y":
            for Category in self.products.items():
                print(f"Category are present in the Webshopi= {Category[0]}")
        elif user_choice == "N":
            print("\n")
            print(f"Thank you for visiting")


        self.user_choice_category_name = input("\nEnter product category name: ")
        if self.user_choice_category_name in self.products:
            print('------we have many products hope you likes------')
            for item in self.products[self.user_choice_category_name]:
                print(item, self.products[self.user_choice_category_name][item])



        print('-------------------------------------------------------')
        self.admin_talk = input('What you want to buys: ')
        if self.admin_talk in self.products[self.user_choice_category_name] :
            print('------yes we have this in the stock you can buy this.------')
            for item01 in self.products[self.user_choice_category_name].keys() :
                if item01 == self.admin_talk:
                   print(f"{item01}")
        else:
            print('------not in a stock------')
            return self.product()


    def payment_method(self):
        user_cc_limit = 20000000
        user_gpay_balance = 20000000
        user_paytm_balance = 10000000
        user_bob_bank_balance = 10000000
        self.payable_ammount = 0
        self.GstAmmount = 0
        self.Final_Price = 0


        print("\n")
        pay_choice=int(input(f"{self.Username} How Would you like to pay?:"
              f"\n1.Credit card"
              f"\n2.Google pay\n"
              f"3.Paytm\n"
              f"4.Net Banking\n"
              f"5.Cash On Dilevery\n"
                             f"Put[1,2,3,4,5] According to option:  "))

        if pay_choice == 1:
            credit_card = input("\nEnter credit card number: ")
            if credit_card.isnumeric() and len(credit_card) == 16:
                print("\nYour credit card number is valid")


                credit_card_cvv = input("Enter the cvv number: ")
                if len(credit_card_cvv) == 3 and credit_card_cvv.isnumeric():
                    print(f"{credit_card} and {credit_card_cvv} is valid "
                          f"\npayment processing..........\n"
                          f"Done ✅ ")


                    for i in self.products[self.user_choice_category_name].keys():
                        if i == self.admin_talk and user_cc_limit >= self.payable_ammount:
                            self.payable_ammount=(self.products[self.user_choice_category_name][i])
                            print("---------------------------------------")
                            print(f" You buy {self.admin_talk}")


                            if self.user_choice_category_name in [
                                "Computing & Productivity",
                                "Mobile & Communication",
                                "Audio & Entertainment",
                                "Accessories & Peripherals"
                            ]:
                                self.GstAmmount = (self.payable_ammount * 18) / 100
                            elif self.user_choice_category_name == "Jewellery & Accessories":
                                self.GstAmmount = (self.payable_ammount * 28) / 100
                            elif self.user_choice_category_name in [
                                "Stationary & Office Essentials",
                                "Clothing & Apparel",
                                "Footwear"
                            ]:
                                self.GstAmmount = (self.payable_ammount * 5) / 100
                            else:
                                self.GstAmmount = 0
                                print("\nYou are not authorized to use this product. GST is pending.....")

                            print(f"\nGst Ammount on the product is {self.GstAmmount}")
                            self.Final_price = self.payable_ammount + self.GstAmmount
                            print(f"\n{self.Final_price} is the final price")
                            print(f"\nYour Available Balance is {user_cc_limit - self.payable_ammount - self.GstAmmount}")

            else:
                print("\nYour credit card number is invalid")




        elif pay_choice == 2:
            google_pay = input("\nEnter Your Google pay number: ")
            if google_pay.isnumeric() and len(google_pay) == 10 :
                print(f"\nYour Google pay number is valid \n"
                      f"Sending the payment request on your Google pay number{google_pay}")
                utr_no = (input("\nEnter your Utr no or Transaction number: "))
                if utr_no.isnumeric() and len(utr_no) == 10:
                    print("is valid Payment Done ✅")

                    for i in self.products[self.user_choice_category_name].keys():
                        if i == self.admin_talk and user_gpay_balance >= self.payable_ammount:
                            self.payable_ammount = (self.products[self.user_choice_category_name][i])
                            print("---------------------------------------")
                            print(f" Debited Ammount is {self.payable_ammount}")
                            print(f" You buy {self.admin_talk}")


                            if self.user_choice_category_name in [
                                "Computing & Productivity",
                                "Mobile & Communication",
                                "Audio & Entertainment",
                                "Accessories & Peripherals"
                            ]:
                                self.GstAmmount = (self.payable_ammount * 18) / 100
                            elif self.user_choice_category_name == "Jewellery & Accessories":
                                self.GstAmmount = (self.payable_ammount * 28) / 100
                            elif self.user_choice_category_name in [
                                "Stationary & Office Essentials",
                                "Clothing & Apparel",
                                "Footwear"
                            ]:
                                self.GstAmmount = (self.payable_ammount * 5) / 100
                            else:
                                self.GstAmmount = 0
                                print("\nYou are not authorized to use this product. GST is pending.....")

                            print(f"\nGst Ammount on the product is {self.GstAmmount}")
                            self.Final_price = self.payable_ammount + self.GstAmmount
                            print(f"\n{self.Final_price} is the final price")
                            print(
                                f"\nYour Available Balance is {user_gpay_balance - self.payable_ammount - self.GstAmmount}")

                else:
                    print(f"{utr_no} and {utr_no} is invalid \n")
            else:
                print("\nYour Google pay number is invalid")



        elif pay_choice == 3:
            paytm = input("\nEnter Your Google pay number: ")
            if paytm.isnumeric() and len(paytm) == 10:
                print(f"\nYour Paytm pay number is valid \n"
                      f"Sending the payment request on your Google pay number{paytm}")
                utr_no = (input("\nEnter your Utr no or Transaction number: "))
                if utr_no.isnumeric() and len(utr_no) == 10:
                    print("is valid Payment Done ✅")

                    for i in self.products[self.user_choice_category_name].keys():
                        if i == self.admin_talk and user_paytm_balance >= self.payable_ammount:
                            self.payable_ammount = (self.products[self.user_choice_category_name][i])
                            print("---------------------------------------")
                            print(f" Debited Ammount is {self.payable_ammount}")
                            print(f" You buy {self.admin_talk}")




                            if self.user_choice_category_name in [
                                "Computing & Productivity",
                                "Mobile & Communication",
                                "Audio & Entertainment",
                                "Accessories & Peripherals"
                            ]:
                                self.GstAmmount = (self.payable_ammount * 18) / 100
                            elif self.user_choice_category_name == "Jewellery & Accessories":
                                self.GstAmmount = (self.payable_ammount * 28) / 100
                            elif self.user_choice_category_name in [
                                "Stationary & Office Essentials",
                                "Clothing & Apparel",
                                "Footwear"
                            ]:
                                self.GstAmmount = (self.payable_ammount * 5) / 100
                            else:
                                self.GstAmmount = 0
                                print("\nYou are not authorized to use this product. GST is pending.....")

                            print(f"\nGst Ammount on the product is {self.GstAmmount}")
                            self.Final_price = self.payable_ammount + self.GstAmmount
                            print(f"\n{self.Final_price} is the final price")
                            print(
                                f"\nYour Available Balance is {user_paytm_balance - self.payable_ammount - self.GstAmmount}")

                else:
                    print(f"{utr_no} and {utr_no} is invalid \n")
            else:
                print("\nYour Google pay number is invalid")

        elif pay_choice == 4:
            accountnumber= (input("\nEnter your Account number: "))
            if accountnumber.isnumeric() and len(accountnumber) == 14:
                print(f"\nYour Account number is valid \n")
                ifsc_code = input("\nEnter your IFSC code: ")
                if re.match("^[A-Z]{4}0[A-Z0-9]{6}$", ifsc_code):
                    print("Payment Done  ✅ ")
                    for i in self.products[self.user_choice_category_name].keys():
                        if i == self.admin_talk and user_paytm_balance >= self.payable_ammount:
                            self.payable_ammount = (self.products[self.user_choice_category_name][i])
                            print("---------------------------------------")
                            print(f" Debited Ammount is {self.payable_ammount}")
                            print(f" You buy {self.admin_talk}")
                        if self.user_choice_category_name in [
                            "Computing & Productivity",
                            "Mobile & Communication",
                            "Audio & Entertainment",
                            "Accessories & Peripherals"
                        ]:
                            self.GstAmmount = (self.payable_ammount * 18) / 100
                        elif self.user_choice_category_name == "Jewellery & Accessories":
                            self.GstAmmount = (self.payable_ammount * 28) / 100
                        elif self.user_choice_category_name in [
                            "Stationary & Office Essentials",
                            "Clothing & Apparel",
                            "Footwear"
                        ]:
                            self.GstAmmount = (self.payable_ammount * 5) / 100
                        else:
                            self.GstAmmount = 0
                            print("\nYou are not authorized to use this product. GST is pending.....")

                        print(f"\nGst Ammount on the product is {self.GstAmmount}")
                        self.Final_price = self.payable_ammount + self.GstAmmount
                        print(f"\n{self.Final_price} is the final price")
                        print(
                            f"\nYour Available Balance is {user_bob_bank_balance - self.payable_ammount - self.GstAmmount}")
                else:
                    print(f"{ifsc_code}is invalid \n")
            else:
                print("\nYour Account number is invalid")


        elif pay_choice == 5:
            import smtplib
            import random
            from email.message import EmailMessage

            # Generate a 6-digit OTP
            otp = ''.join([str(random.randint(0, 9)) for _ in range(6)])
            print("\nYour OTP is generated")


            try:
                # Set up the server
                self.server = smtplib.SMTP("smtp.gmail.com", 587)
                self.server.starttls()

                from_mail = 'sandipyadav90840@gmail.com'  # Replace with your Gmail
                app_password = 'edbl uugs pakh dadn'  # App password from Gmail

                # Login using app password
                self.server.login(from_mail, app_password)

                # Ask for recipient email
                to_mail = input("Enter your Email address: ")

                # Compose the email
                msg = EmailMessage()
                msg['Subject'] = "OTP Verification"
                msg['From'] = from_mail
                msg['To'] = to_mail

                if self.admin_talk in self.products[self.user_choice_category_name]:
                    self.payable_ammount = self.products[self.user_choice_category_name][self.admin_talk]
                    if user_gpay_balance >= self.payable_ammount:
                        print("---------------------------------------")
                        print(f" Debited Ammount is {self.payable_ammount}")
                        print(f" You buy {self.admin_talk}")

                        if self.user_choice_category_name in [
                            "Computing & Productivity",
                            "Mobile & Communication",
                            "Audio & Entertainment",
                            "Accessories & Peripherals"
                        ]:
                            self.GstAmmount = (self.payable_ammount * 18) / 100
                        elif self.user_choice_category_name == "Jewellery & Accessories":
                            self.GstAmmount = (self.payable_ammount * 28) / 100
                        elif self.user_choice_category_name in [
                            "Stationary & Office Essentials",
                            "Clothing & Apparel",
                            "Footwear"
                        ]:
                            self.GstAmmount = (self.payable_ammount * 5) / 100
                        else:
                            self.GstAmmount = 0
                            print("\nYou are not authorized to use this product. GST is pending.....")

                        print(f"\nGst Ammount on the product is {self.GstAmmount}")
                        self.Final_price = self.payable_ammount + self.GstAmmount

                        msg.set_content(f"""
Dear Customer,

Thank you for choosing WEBSHOPI. Please find the details of your product verification below:

------------------------------------------------------------
🛍️  Product Category: {self.user_choice_category_name}
📦  Product Name: {self.admin_talk}
------------------------------------------------------------
💰  Price (before tax): ₹{self.payable_ammount}
🧾  GST Amount: ₹{self.GstAmmount}
✅  Final Price (incl. GST): ₹{self.Final_price}
------------------------------------------------------------

🔐 Your OTP for product verification is: {otp}

Please use this OTP to complete your verification process.

If you did not initiate this request, please contact our support team immediately.

Best regards,  
WEBSHOPI Team
""")

                        # Send the email
                        self.server.send_message(msg)
                        print("OTP sent successfully!")

                        # Verify OTP
                        input_otp = input("Enter the OTP you received: ")
                        if input_otp == otp:
                            print("✅ OTP verification successful.")
                        else:
                            print("❌ OTP verification failed.")


                        order_ammount = eval(input("\nPay your Order Amount: "))
                        if order_ammount == self.Final_price:
                            print('Have a nice day!')
                        else:
                            print("\n Enter ammount is incorrect")
                    else:
                        print("\nYour OTP number is incorrect\n Order Payment Done ✅\nThanks for shopping with us")

            except Exception as e:
                print(f"An error occurred: {e}")

            finally:
                self.server.quit()




        else:
            print("\nYour option is invalid")


    def gst_reciept(self):
        reciept_of_product = []
        invoice_number01 = lambda: ''.join(random.choices('ADQWERTYUIOHFGBCNMZ' , k=3))
        invoice_number02 = lambda: ''.join(random.choices('0123456789' , k=3))
        invoice = invoice_number01() +invoice_number02()
        reciept_of_product.append("WebShopi Bill Reciept")
        reciept_of_product.append("-------------------------------")
        reciept_of_product.append(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        reciept_of_product.append(f"Invoice Number: {invoice}")
        reciept_of_product.append("----------------------------------")
        reciept_of_product.append(f"{self.Username} choice category:{self.user_choice_category_name}\n{self.Username} Buy product: {self.admin_talk} \n Price: {self.payable_ammount} \n Gst of that product {self.GstAmmount}")
        reciept_of_product.append("----------------------------------")
        reciept_of_product.append(f"Total Price: {self.Final_price}")
        reciept_of_product.append("Thank you | Have a nice day!")
        with open("Reciept_of_Product.txt", "w") as file:
            file.write("\n".join(reciept_of_product))
        print("\nReciept of the Product has been saved on Reciept_of_Product.txt")




Display = Webshopi()
Display.product()
Display.user_display_panel()
Display.payment_method()
Display.gst_reciept()