class PaymentService:
     
     def process_payment(self, amount: float):
          
          print(f"Processing payment of KWD: {amount}")
          
class EmailService:
     
     def send_email(self, message: str):
          
          print(f"Email sent: {message}")
          

class InventoryService:
     
     def reduce_stock(self, quantity: int):
          
          print(f"stock reduced: {quantity}")
          
          
class OrderService:
     
     def __init__(self):
          
          self.payment_service = None
          self.email_service = None
          self.inventory_service = None
          
          
     def set_payment_service(self, payment_service):
          
          self.payment_service = payment_service
          
     def set_email_service(self, email_service):
          
          self.email_service = email_service
          
     def set_inventory_service(self, inventory_service):
          
          self.inventory_service = inventory_service
          
     def place_order(self, amount: float, quantity : int):
          
          if self.payment_service is None:
               
               raise RuntimeError("PaymentService dependency is missing")
          
          
          if self.email_service is None:
               
               raise RuntimeError("EmailServie dependency is missing")
          
          if self.inventory_service is None:
               
               raise RuntimeError("Inventory dependency is missing")
          
          self.payment_service.process_payment(amount)
          
          self.email_service.send_email("Your order payment is completed successfully!")
          
          self.inventory_service.reduce_stock(quantity)
          
          
# creating service objects

payment_service = PaymentService()

email_service = EmailService()

inventory_service = InventoryService()

# Creating order service object

order_service = OrderService()

# Injecting dependency

order_service.set_payment_service(payment_service)
order_service.set_email_service(email_service)
order_service.set_inventory_service(inventory_service)

order_service.place_order(10.00, 2)

