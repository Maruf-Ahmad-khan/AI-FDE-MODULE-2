
class PaymentService:

    def process_payment(self, amount: float): 
         
         print(f"Processing payment: kwd: {amount}")
         
    


class InventoryService:

    def reduce_stock(self, quantity: int):
         
         print(f"reduce quantity : {quantity}")
         
    
class EmailService:
     
     def send_email(self, message: str):
          
          print(f"message sent: {message}")

class OrderService:

    def place_order(self, amount : float, quantity: int, message: str, 
                    payment_service, email_service, inventory_service
                    ):
         
         payment_service.process_payment(amount)
         inventory_service.reduce_stock(quantity)
         email_service.send_email(message)
         
         
    


# Create service objects

payment_service = PaymentService()
inventory_service = InventoryService()
email_service = EmailService()

# Create OrderService object
order_service = OrderService()

# Call place_order() with injected dependencies 

order_service.place_order(amount=10, quantity=2, 
                          message="Email sent successfully!",
                          payment_service=payment_service, inventory_service=inventory_service,
                          email_service=email_service)
     
     