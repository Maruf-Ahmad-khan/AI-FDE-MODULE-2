from fastapi import FastAPI, Depends

app = FastAPI()

class EmailService:
     
     def __init__(self, sender : str = "admin@nec.com"):
          
          self.sender = sender
          
     def send_email(self, message : str):
          
          return {
               
               "sender": self.sender,
               "message": message
          }
          
          
@app.get("/send-email")

def send_email(email_service: EmailService = Depends(EmailService)):
     
     return email_service.send_email("Your order is confirmed now!")