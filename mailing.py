
import gmail
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# Email configuration
email = 'at969064@gmail.com'
pwd = 'suoj qrzo fmep nmdy'  # app password

def send_bill(uemail, usub, utext, pdf_path=None):
    """
    Send email with or without PDF attachment
    """
    try:
        con = gmail.GMail(email, pwd)
        
        if pdf_path and os.path.exists(pdf_path):
            # Send email with PDF attachment
            msg = gmail.Message(
                to=uemail,
                subject=usub,
                text=utext,
                attachments=[pdf_path]
            )
            print(f'Email with PDF attachment sent successfully to {uemail}')
        else:
            # Send simple text email
            msg = gmail.Message(
                to=uemail,
                subject=usub,
                text=utext
            )
            print(f'Text email sent successfully to {uemail}')
        
        con.send(msg)
        return True
        
    except Exception as e:
        print(f"Email sending failed: {e}")
        return False

def create_pdf_from_bill_content(bill_content, filename="restaurant_bill.pdf"):
    """
    Create PDF from the exact bill content that shows in Show Bill window
    """
    try:
        c = canvas.Canvas(filename, pagesize=letter)
        width, height = letter
        
        # Start position
        y_position = height - 50
        line_height = 15
        
        # Split bill content into lines
        lines = bill_content.split('\n')
        
        # Set font for the entire bill
        c.setFont("Courier", 10)  # Courier font for fixed width like terminal
        
        # Draw each line of the bill
        for line in lines:
            c.drawString(50, y_position, line)
            y_position -= line_height
            
            # Page break if needed
            if y_position < 50:
                c.showPage()
                y_position = height - 50
                c.setFont("Courier", 10)
        
        c.save()
        print(f"PDF created from bill content: {filename}")
        return filename
        
    except Exception as e:
        print(f"PDF creation from bill content failed: {e}")
        return None