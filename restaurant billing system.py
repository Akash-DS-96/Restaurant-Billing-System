from tkinter import Tk, Label, Frame, Entry, Button, messagebox, END, Toplevel, DISABLED,Text
from tkinter.ttk import Combobox, Treeview, Style
import sqlite3
import time
import os
from PIL import Image, ImageTk
import Generator
import mailing



# Email function from mailing module
def send_bill(uemail, usub, utext):
    try:
        mailing.send_bill(uemail, usub, utext)
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False

# ------------------- Time Update -------------------
def update_time():
    dt = time.strftime("%A, %d-%b-%Y ⏰%r")
    lbl_dt.config(text=dt)
    root.after(1000, update_time)



# ------------------- Admin Frame -------------------
def admin_frame():
    admin_frm = Frame(root, highlightbackground='black', highlightthickness=2)
    admin_frm.configure(bg='#4CAF50')
    admin_frm.place(relx=0, rely=.17, relwidth=1, relheight=.74)

    # ---------------- ADMIN BUTTONS ----------------
    lbl_wel = Label(admin_frm, text='Welcome Admin...', font=('arial', 13, 'bold'), bg='#4CAF50')
    lbl_wel.place(relx=0, rely=0)

    btn_bill = Button(admin_frm, text='  Billing     ', bg='#FFF8E1',
                      font=('arial', 19, 'bold'), bd=5, command=lambda:[admin_frm.destroy(), bill_frame()])
    btn_bill.place(relx=.45, rely=.13)

    btn_add = Button(admin_frm, text=' Add Item  ', bg='#FFF8E1',
                     font=('arial', 19, 'bold'), bd=5, command=lambda:[admin_frm.destroy(), additem_frame()])
    btn_add.place(relx=.45, rely=.33)

    btn_edit = Button(admin_frm, text=' Edit Price ', bg='#FFF8E1',
                      font=('arial', 19, 'bold'), bd=5, command=lambda:[admin_frm.destroy(), edit_frame()])
    btn_edit.place(relx=.45, rely=.53)

    btn_logout = Button(admin_frm, text='Logout', bg='sky blue',
                        font=('arial', 13, 'bold'), bd=5, command=lambda:[admin_frm.destroy(), main_frame()])
    btn_logout.place(relx=.95, rely=.0)

    # ---------------- ADD ITEM FRAME ----------------
    def additem_frame():
        additem_frm = Frame(root, highlightbackground='black', highlightthickness=2)
        additem_frm.configure(bg="#8F4185")
        additem_frm.place(relx=0, rely=.17, relwidth=1, relheight=.74)

        lbl_wel = Label(additem_frm, text='Welcome Admin...', font=('arial', 13, 'bold'), bg='#8F4185')
        lbl_wel.place(relx=0, rely=0)

        lbl_title = Label(additem_frm, text='Add Item', font=('arial', 29, 'bold', 'underline'),
                          bg='#8F4185', fg='#E6E6FA')
        lbl_title.place(relx=.46, rely=0)

        lbl_itemname = Label(additem_frm, text='Item Name', font=('arial', 20, 'bold'), bg='#8F4185', fg='black')
        lbl_itemname.place(relx=.35, rely=.2)

        e_itemname = Entry(additem_frm, bd=5, font=('arial', 16))
        e_itemname.place(relx=.48, rely=.2)

        lbl_price = Label(additem_frm, text='Price/Unit', font=('arial', 20, 'bold'), bg='#8F4185', fg='black')
        lbl_price.place(relx=.35, rely=.34)

        e_price = Entry(additem_frm, bd=5, font=('arial', 16))
        e_price.place(relx=.48, rely=.34)

        lbl_category = Label(additem_frm, text='Category', font=('arial', 20, 'bold'), bg='#8F4185', fg='black')
        lbl_category.place(relx=.35, rely=.48)

        e_category = Entry(additem_frm, bd=5, font=('arial', 16))
        e_category.place(relx=.48, rely=.48)

        def back_to_admin():
            additem_frm.destroy()
            admin_frame()

        def logout():
            additem_frm.destroy()
            main_frame()

        def add_item_to_db():
            item_name = e_itemname.get().strip()
            price = e_price.get().strip()
            category = e_category.get().strip()
            
            if not item_name or not price or not category:
                messagebox.showerror("Error", "All fields are required!")
                return
            
            try:
                price = float(price)
            except ValueError:
                messagebox.showerror("Error", "Invalid price!")
                return
            
            try:
                conobj = sqlite3.connect('restaurantap.sqlite')
                curobj = conobj.cursor()
                curobj.execute("INSERT INTO menu (item, price, category) VALUES (?, ?, ?)", 
                              (item_name, price, category))
                conobj.commit()
                conobj.close()
                messagebox.showinfo("Success", "Item added successfully!")
                e_itemname.delete(0, END)
                e_price.delete(0, END)
                e_category.delete(0, END)
                e_itemname.focus()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add item: {str(e)}")

        btn_back = Button(additem_frm, text='Back', bg='sky blue', command=back_to_admin,
                          font=('arial', 13, 'bold'), bd=5)
        btn_back.place(relx=0, rely=.04)

        btn_update = Button(additem_frm, text='  Add  ', bg='sky blue', font=('arial', 16, 'bold'), 
                           bd=5, command=add_item_to_db)
        btn_update.place(relx=.49, rely=.57)

        def reset_fields():
            e_itemname.delete(0, END)
            e_price.delete(0, END)
            e_category.delete(0, END)
            e_itemname.focus()

        btn_reset = Button(additem_frm, text='Reset', bg='sky blue', font=('arial', 16, 'bold'), 
                          bd=5, command=reset_fields)
        btn_reset.place(relx=.58, rely=.57)

        btn_logout = Button(additem_frm, text='Logout', bg='sky blue', font=('arial', 13, 'bold'),
                            bd=5, command=logout)
        btn_logout.place(relx=.95, rely=.0)

    # ---------------- EDIT FRAME ----------------
    def edit_frame():
        edit_frm = Frame(root, highlightbackground='black', highlightthickness=2)
        edit_frm.configure(bg="#5C4CAF")
        edit_frm.place(relx=0, rely=.17, relwidth=1, relheight=.74)

        lbl_wel = Label(edit_frm, text='Welcome Admin...', font=('arial', 13, 'bold'), bg='#5C4CAF')
        lbl_wel.place(relx=0, rely=0)

        lbl_title = Label(edit_frm, text='Edit Price', font=('arial', 29, 'bold', 'underline'),
                          bg='#5C4CAF', fg='green')
        lbl_title.place(relx=.46, rely=0)

        lbl_category = Label(edit_frm, text='Category', font=('arial', 20, 'bold'), bg='#5C4CAF', fg='black')
        lbl_category.place(relx=.35, rely=.2)

        lbl_item = Label(edit_frm, text='Select Item', font=('arial', 20, 'bold'), bg='#5C4CAF', fg='black')
        lbl_item.place(relx=.35, rely=.33)

        # Get categories from database
        def get_categories():
            conobj = sqlite3.connect('restaurantap.sqlite')
            curobj = conobj.cursor()
            curobj.execute("SELECT DISTINCT category FROM menu")
            categories = [row[0] for row in curobj.fetchall()]
            conobj.close()
            return categories

        cb_category = Combobox(edit_frm, values=get_categories(), font=('arial', 16, 'bold'))
        cb_category.place(relx=.48, rely=.2, width=250)

        cb_item = Combobox(edit_frm, font=('arial', 16, 'bold'))
        cb_item.place(relx=.48, rely=.33, width=250)

        lbl_price = Label(edit_frm, text='Set Price', font=('arial', 20, 'bold'), bg='#5C4CAF', fg='black')
        lbl_price.place(relx=.35, rely=.48)

        e_price = Entry(edit_frm, bd=5, font=('arial', 16))
        e_price.place(relx=.48, rely=.48)

        # Function to get items by category
        def get_items_by_category(category):
            conobj = sqlite3.connect('restaurantap.sqlite')
            curobj = conobj.cursor()
            curobj.execute("SELECT item FROM menu WHERE category=?", (category,))
            items = [row[0] for row in curobj.fetchall()]
            conobj.close()
            return items

        # Function to get current price
        def get_current_price():
            item = cb_item.get()
            if item:
                conobj = sqlite3.connect('restaurantap.sqlite')
                curobj = conobj.cursor()
                curobj.execute("SELECT price FROM menu WHERE item=?", (item,))
                result = curobj.fetchone()
                conobj.close()
                if result:
                    e_price.delete(0, END)
                    e_price.insert(0, str(result[0]))

        def update_items(event):
            selected = cb_category.get()
            if selected:
                items = get_items_by_category(selected)
                cb_item['values'] = items
                if items:
                    cb_item.set(items[0])
                    get_current_price()

        def update_price():
            item = cb_item.get()
            new_price = e_price.get().strip()
            
            if not item or not new_price:
                messagebox.showerror("Error", "Please select item and enter new price!")
                return
            
            try:
                new_price = float(new_price)
            except ValueError:
                messagebox.showerror("Error", "Invalid price!")
                return
            
            try:
                conobj = sqlite3.connect('restaurantap.sqlite')
                curobj = conobj.cursor()
                curobj.execute("UPDATE menu SET price=? WHERE item=?", (new_price, item))
                conobj.commit()
                conobj.close()
                messagebox.showinfo("Success", f"Price updated for {item}!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to update price: {str(e)}")

        cb_category.bind("<<ComboboxSelected>>", update_items)
        cb_item.bind("<<ComboboxSelected>>", lambda e: get_current_price())

        # Set initial values
        categories = get_categories()
        if categories:
            cb_category.set(categories[0])
            update_items(None)

        def back_to_admin():
            edit_frm.destroy()
            admin_frame()

        def logout():
            edit_frm.destroy()
            main_frame()

        def reset_fields():
            e_price.delete(0, END)
            if cb_item.get():
                get_current_price()

        btn_back = Button(edit_frm, text='Back', bg='sky blue', command=back_to_admin,
                          font=('arial', 13, 'bold'), bd=5)
        btn_back.place(relx=0, rely=.04)

        btn_update = Button(edit_frm, text='  Update  ', bg='sky blue', font=('arial', 16, 'bold'), 
                           bd=5, command=update_price)
        btn_update.place(relx=.49, rely=.57)

        btn_reset = Button(edit_frm, text='Reset', bg='sky blue', font=('arial', 16, 'bold'), 
                          bd=5, command=reset_fields)
        btn_reset.place(relx=.58, rely=.57)

        btn_logout = Button(edit_frm, text='Logout', bg='sky blue', font=('arial', 13, 'bold'),
                            bd=5, command=logout)
        btn_logout.place(relx=.95, rely=.0)

    # ---------------- BILL FRAME ----------------
    def bill_frame():
        bill_frm = Frame(root, highlightbackground='black', highlightthickness=2, bg="#4CAFA8")
        bill_frm.place(relx=0, rely=.17, relwidth=1, relheight=.74)

        lbl_wel = Label(bill_frm, text='Welcome Admin...', font=('arial', 13, 'bold'), bg='#4CAFA8')
        lbl_wel.place(relx=0, rely=0)

        lbl_title = Label(bill_frm, text='Billing', font=('arial', 29, 'bold', 'underline'),
                        bg='#4CAFA8', fg='purple')
        lbl_title.place(relx=.46, rely=0)

        # --- Database Functions ---
        def get_categories():
            try:
                conobj = sqlite3.connect('restaurantap.sqlite')
                curobj = conobj.cursor()
                curobj.execute("SELECT DISTINCT category FROM menu")
                rows = curobj.fetchall()
                categories = [row[0] for row in rows]
                conobj.close()
                return categories
            except Exception as e:
                print(f"Error getting categories: {e}")
                return ['Breakfast', 'Thali', 'Starters', 'Main Course', 'Breads', 'Rice & Biryani', 'South Indian', 'Fried Rice & Noodles', 'Hot & Cold Beverages']

        def fetch_items(category_name):
            try:
                conobj = sqlite3.connect('restaurantap.sqlite')
                curobj = conobj.cursor()
                curobj.execute("SELECT item FROM menu WHERE category=?", (category_name,))
                rows = curobj.fetchall()
                conobj.close()
                return [r[0] for r in rows]
            except Exception as e:
                print(f"Error fetching items: {e}")
                return []

        def get_price(item):
            try:
                conobj = sqlite3.connect('restaurantap.sqlite')
                curobj = conobj.cursor()
                curobj.execute("SELECT price FROM menu WHERE item=?", (item,))
                row = curobj.fetchone()
                conobj.close()
                return row[0] if row else 0
            except Exception as e:
                print(f"Error getting price: {e}")
                return 0

        # --- UI Elements ---
        lbl_category = Label(bill_frm, text='Category', font=('arial', 16, 'bold'), bg='#4CAFA8', fg='black')
        lbl_category.place(relx=.05, rely=.15)

        cb_category = Combobox(bill_frm, font=('arial', 14), state="readonly")
        cb_category.place(relx=.05, rely=.22, width=200, height=30)
        
        lbl_item = Label(bill_frm, text='Select Item', font=('arial', 16, 'bold'), bg='#4CAFA8', fg='black')
        lbl_item.place(relx=.05, rely=.32)

        cb_item = Combobox(bill_frm, font=('arial', 14), state="readonly")
        cb_item.place(relx=.05, rely=.39, width=200, height=30)

        lbl_qty = Label(bill_frm, text='Quantity', font=('arial', 16, 'bold'), bg='#4CAFA8', fg='black')
        lbl_qty.place(relx=.05, rely=.49)

        cb_qty = Combobox(bill_frm, values=[str(i) for i in range(1, 51)], font=('arial', 14), state="readonly")
        cb_qty.place(relx=.05, rely=.56, width=200, height=30)
        cb_qty.set('1')

        # --- Email Section ---
        lbl_email = Label(bill_frm, text='Customer Email', font=('arial', 16, 'bold'), bg='#4CAFA8', fg='black')
        lbl_email.place(relx=.05, rely=.77)

        e_email = Entry(bill_frm, font=('arial', 14), bd=3)
        e_email.place(relx=.05, rely=.83, width=200, height=30)
        e_email.config(state='disabled')

        btn_send_email = Button(bill_frm, text='Send PDF Bill', bg='lightgreen', 
                            font=('arial', 14, 'bold'), bd=4, state='disabled')
        btn_send_email.place(relx=.05, rely=.9, width=200, height=35)

        # --- Update items when category changes ---
        def update_items(event=None):
            category = cb_category.get()
            if category:
                items = fetch_items(category)
                cb_item['values'] = items
                if items:
                    cb_item.set(items[0])
                else:
                    cb_item.set('')

        # Load categories
        categories = get_categories()
        cb_category['values'] = categories
        if categories:
            cb_category.set(categories[0])
            update_items()

        cb_category.bind("<<ComboboxSelected>>", update_items)

        # --- Treeview for bill items ---
        columns = ('Item', 'Qty', 'Price', 'Total')
        tree = Treeview(bill_frm, columns=columns, show='headings', height=12)
        
        tree.heading('Item', text='Item')
        tree.heading('Qty', text='Qty')
        tree.heading('Price', text='Price')
        tree.heading('Total', text='Total')
        
        tree.column('Item', width=200, anchor='w')
        tree.column('Qty', width=80, anchor='center')
        tree.column('Price', width=100, anchor='center')
        tree.column('Total', width=100, anchor='center')
        
        tree.place(relx=.3, rely=.15, relwidth=.65, relheight=.6)

        # --- Add item function ---
        def add_item():
            item = cb_item.get()
            qty = cb_qty.get()
            
            if not item:
                messagebox.showwarning("Warning", "Please select an item.")
                return
            
            try:
                qty = int(qty)
            except:
                messagebox.showerror("Error", "Invalid quantity.")
                return

            price = get_price(item)
            if price == 0:
                messagebox.showerror("Error", "Could not get price for selected item.")
                return

            total = price * qty
            tree.insert("", END, values=(item, qty, f"₹{price}", f"₹{total}"))

        # --- Delete selected item ---
        def delete_item():
            selected = tree.selection()
            if not selected:
                messagebox.showinfo("Info", "Please select an item to delete.")
                return
            for sel in selected:
                tree.delete(sel)

        # --- Calculate Total Amount ---
        def calculate_total():
            total_amt = 0
            for child in tree.get_children():
                values = tree.item(child)['values']
                total_str = values[3].replace('₹', '') if isinstance(values[3], str) else str(values[3])
                total_amt += float(total_str)
            return total_amt

       

        # --- Generate Text Bill Content ---
        def generate_bill_content():
            bill_lines = []
            bill_lines.append("=" * 50)
            bill_lines.append("           RESTAURANT BILL")
            bill_lines.append("=" * 50)
            bill_lines.append(f"Date: {time.strftime('%d-%b-%Y %H:%M:%S')}")
            bill_lines.append("-" * 50)
            bill_lines.append(f"{'Item':<25} {'Qty':<6} {'Price':<10} {'Total':<10}")
            bill_lines.append("-" * 50)
            
            for child in tree.get_children():
                item, qty, price, total = tree.item(child)['values']
                bill_lines.append(f"{item:<25} {qty:<6} {price:<10} {total:<10}")
            
            bill_lines.append("-" * 50)
            total_amt = calculate_total()
            bill_lines.append(f"{'TOTAL AMOUNT:':<41} ₹{total_amt}")
            bill_lines.append("=" * 50)
            bill_lines.append("        Thank you for visiting!")
            bill_lines.append("        Please visit again!")
            
            return "\n".join(bill_lines)

        # --- Send PDF Bill via Email ---
        def send_pdf_bill():
            customer_email = e_email.get().strip()
            
            if not customer_email:
                messagebox.showerror("Error", "Please enter customer email!")
                return
            
            if "@" not in customer_email or "." not in customer_email:
                messagebox.showerror("Error", "Please enter valid email address!")
                return
            
            try:
                # Generate the EXACT bill content that shows in Show Bill
                bill_content = generate_bill_content()
                
                # Create PDF from the exact bill content (SHOW BILL WALA CONTENT)
                pdf_filename = f"restaurant_bill_{time.strftime('%Y%m%d_%H%M%S')}.pdf"
                pdf_file = mailing.create_pdf_from_bill_content(bill_content, pdf_filename)
                
                if not pdf_file:
                    messagebox.showerror("Error", "Failed to generate PDF bill!")
                    return
                
                # Prepare email content
                total_amt = calculate_total()
                subject = f"Restaurant Bill - {time.strftime('%d-%b-%Y %H:%M')}"
                message = f"""Dear Customer,

Thank you for dining with us!

Please find your detailed bill attached as a PDF file.

Bill Summary:
- Total Amount: ₹{total_amt}
- Date: {time.strftime('%d-%b-%Y %H:%M:%S')}

We appreciate your business and hope to serve you again soon!

Best regards,
Restaurant Team
"""
                # Send email with PDF attachment
                success = mailing.send_bill(customer_email, subject, message, pdf_file)
                
                if success:
                    messagebox.showinfo("Success", f"PDF Bill sent successfully to {customer_email}!")
                    # Reset email field
                    e_email.delete(0, END)
                    e_email.config(state='disabled')
                    btn_send_email.config(state='disabled')
                    
                    # Delete PDF file after sending
                    try:
                        if os.path.exists(pdf_file):
                            os.remove(pdf_file)
                            print(f"PDF file deleted: {pdf_file}")
                    except Exception as e:
                        print(f"Error deleting PDF: {e}")
                        
                else:
                    messagebox.showerror("Error", "Failed to send email. Please check email configuration.")
                    
            except Exception as e:
                messagebox.showerror("Error", f"Failed to send email: {str(e)}")

        # --- Enable Email Section ---
        def enable_email_section():
            if not tree.get_children():
                messagebox.showinfo("Info", "No items added to bill!")
                return
            
            # Enable email entry and send button
            e_email.config(state='normal')
            btn_send_email.config(state='normal')
            e_email.focus()
            messagebox.showinfo("Info", "Email section enabled! Enter customer email and click 'Send PDF Bill'.")

        # --- Show Final Bill ---
        def show_final_bill():
            if not tree.get_children():
                messagebox.showinfo("Info", "No items added to bill!")
                return
                
            total_amt = calculate_total()
            bill_content = generate_bill_content()

            # Create bill window
            top = Toplevel(bill_frm)
            top.title("Final Bill")
            top.geometry("500x500")
            top.configure(bg='white')
            top.resizable(False, False)
            
            # Bill display
            lbl_bill_title = Label(top, text="RESTAURANT BILL", font=('arial', 20, 'bold'), 
                                bg='white', fg='blue')
            lbl_bill_title.pack(pady=10)
            
            # Text widget for bill
            text_bill = Text(top, font=('courier', 11), width=58, height=22, bg='lightyellow')
            text_bill.pack(padx=20, pady=10)
            text_bill.insert(END, bill_content)
            text_bill.config(state=DISABLED)
            
            # Close button
            btn_close = Button(top, text="Close", bg='lightcoral',
                            font=('arial', 12, 'bold'), bd=3, command=top.destroy)
            btn_close.pack(pady=10)

        # --- Buttons ---
        btn_back = Button(bill_frm, text='Back', bg='sky blue', 
                        command=lambda: [bill_frm.destroy(), admin_frame()],
                        font=('arial', 12, 'bold'), bd=3)
        btn_back.place(relx=0, rely=0.04, width=80, height=30)

        btn_add = Button(bill_frm, text='Add Item', bg='lightgreen', 
                        font=('arial', 14, 'bold'), bd=4, command=add_item)
        btn_add.place(relx=.05, rely=.65, width=120, height=35)

        btn_delete = Button(bill_frm, text='Delete Item', bg='lightcoral', 
                            font=('arial', 14, 'bold'), bd=4, command=delete_item)
        btn_delete.place(relx=.15, rely=.65, width=120, height=35)

        # Final Bill button - yeh enable karega email section
        btn_finalbill = Button(bill_frm, text='Final Bill', bg='orange',
                            font=('arial', 14, 'bold'), bd=4, command=enable_email_section)
        btn_finalbill.place(relx=.6, rely=.8, width=120, height=35)

        # Show Bill button - sirli bill dikhane ke liye
        btn_show_bill = Button(bill_frm, text='Show Bill', bg='lightblue',
                            font=('arial', 14, 'bold'), bd=4, command=show_final_bill)
        btn_show_bill.place(relx=.75, rely=.8, width=120, height=35)

        btn_logout = Button(bill_frm, text='Logout', bg='sky blue',
                            font=('arial', 12, 'bold'), bd=3, 
                            command=lambda: [bill_frm.destroy(), main_frame()])
        btn_logout.place(relx=.952, rely=.0)

        # Set command for send email button
        btn_send_email.config(command=send_pdf_bill)

# ------------------- Main Login Frame -------------------
def main_frame():
    def refresh_captch():
        nonlocal gen_captch
        gen_captch = Generator.generate_captcha()
        lbl_captch.config(text=gen_captch)

    

    def login():
        # Simple login - you can add proper validation
        uname = e_username.get().strip()
        pwd = e_pass.get().strip()
        ucaptcha = e_captch.get().strip()
        gen_captch = lbl_captch.cget("text").strip()

        # 1️⃣ Empty field check
        if uname == "" or pwd == "":
            messagebox.showerror("Error", "Username and Password cannot be empty!")
            return

        # 2️⃣ Captcha check
        if ucaptcha != gen_captch.replace(' ', ''):
            messagebox.showerror("Login", "Invalid Captcha")
            return

        # 3️⃣ Validate credentials
        if uname == 'Akash' and pwd == 'Admin':  # login credentials password
            messagebox.showinfo("Success", f"Welcome {uname}!")
            frm.destroy()
            admin_frame()
        else:
            messagebox.showerror("Error", "Invalid username or password!")
            refresh_captch()
            e_pass.delete(0, END)
            e_captch.delete(0, END)
            e_pass.focus()
        

    frm = Frame(root, highlightbackground='black', highlightthickness=2)
    frm.configure(bg='pink')
    frm.place(relx=0, rely=.17, relwidth=1, relheight=.74)

    lbl_username = Label(frm, text='Username', font=('arial', 20, 'bold'), bg='pink', fg='black')
    lbl_username.place(relx=.3, rely=.2)

    e_username = Entry(frm, font=('arial', 20, 'bold'), bd=5)
    e_username.place(relx=.4, rely=.2)
    e_username.focus()

    lbl_pass = Label(frm, text='Password', font=('arial', 20, 'bold'), bg='pink', fg='black')
    lbl_pass.place(relx=.3, rely=.33)

    e_pass = Entry(frm, font=('arial', 20, 'bold'), bd=5, show='*')
    e_pass.place(relx=.4, rely=.33)

    gen_captch = Generator.generate_captcha()
    lbl_captch = Label(frm, text=gen_captch, width=15, font=('arial', 20, 'bold'), bg='purple', fg='white')
    lbl_captch.place(relx=.4, rely=.43)

    lbl_user_captch = Label(frm, text='Captcha', font=('arial', 20, 'bold'), bg='pink', fg='black')
    lbl_user_captch.place(relx=.3, rely=.5)

    e_captch = Entry(frm, font=('arial', 20, 'bold'), bd=5)
    e_captch.place(relx=.4, rely=.5)

    btn_refresh = Button(frm, text='🔄', bg='sky blue', font=('arial', 16, 'bold'), command=refresh_captch)
    btn_refresh.place(relx=.57, rely=.425)

    btn_login = Button(frm, text='Login', bg='sky blue', font=('arial', 16, 'bold'), bd=5, command=login)
    btn_login.place(relx=.43, rely=.6)

    def reset_fields():
        e_username.delete(0, END)
        e_pass.delete(0, END)
        e_captch.delete(0, END)
        e_username.focus()
        refresh_captch()

    btn_reset = Button(frm, text='Reset', bg='sky blue', font=('arial', 16, 'bold'), bd=5, command=reset_fields)
    btn_reset.place(relx=.51, rely=.6)

   
# ------------------- Root Window -------------------
root = Tk()
root.state('zoomed')
root.resizable(width=False, height=False)
root.configure(bg='sky blue')
root.title("Restaurant Billing System")

lb1_title = Label(root, text="Restaurant Billing System",
                  font=('arial', 50, 'bold', 'underline'), bg='sky blue')
lb1_title.pack()

lbl_dt = Label(root, text='', font=('arial', 20, 'bold'), bg='sky blue', fg='green')
lbl_dt.pack()
update_time()

# Logo handling
try:
    img = Image.open('logo2.webp').resize((300, 150))
    img_pil = ImageTk.PhotoImage(img, master=root)
    lbl_logo = Label(root, image=img_pil)
    lbl_logo.place(x=0, y=0)
except:
    print("Logo image not found")

try:
    img2 = Image.open('logo2.webp').resize((300, 150))
    img2_pil = ImageTk.PhotoImage(img2, master=root)
    lbl_logo2 = Label(root, image=img2_pil)
    lbl_logo2.place(relx=0.81, rely=0)
except:
    print("Logo image not found")

lbl_footer = Label(root, text='Developed by: AKASH\n📞8287117153',
                   font=('arial', 20, 'bold'), bg='sky blue')
lbl_footer.pack(side='bottom')

main_frame()
root.mainloop()