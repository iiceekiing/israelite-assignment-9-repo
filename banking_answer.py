import random

class BankAccount:
    promo_prize = 2_000
    
    def __init__(self, name, acct_balance, isPromo = False, freezed = False, isAdmin = False):
         if isPromo:
          acct_balance += self.promo_prize
         self.name = name
         self.freezed = False
         self.account_number = random.randint(1000000000, 9999999999)
         self.acct_balance = acct_balance

    def deposit(self, amount):
     if self.freezed:
      print(f"hello {self.name} your account number: {self.account_number} has been freezed, you can't withdraw")
     else:
      if amount > 0:
       self.acct_balance += amount
      else:
       print("insufficient!, can't deposit less than")
  
    def withdraw(self, amount):
     if self.freezed:
      print(f"hello {self.name} your account number: {self.account_number} has been freezed, you can't withdraw")
     else:
      if self.acct_balance >= amount:
       self.acct_balance -= amount
      
    def transfer(self, reciever, amount):
     if self.acct_balance >= amount:
      reciever.acct_balance += amount
     else:
      return "insufficient account balance"
    
    def balance(self):
     return self.acct_balance
   
    def freez(self, isAdmin = True, ban= True):
     if self.self == isAdmin:
      self.freezed = freez
      
    def admin(self):
      
      
    def message(self):
     msg = input("""select how to recieve transactionessages:
      'sms' to recieved via sms
      'email' to recieved via your email
      'both' to recieve on both platform
     """
     )
     
     if msg == "sms":
      return f"sms: {transaction_status}"
     elif msg == "email":
      return f"email: {transaction_status}"
     elif msg == "both":
      
     


joy = BankAccount("Joy", 5000, True)

isAdmin.joy(True)

joe = BankAccount("Joe", 4000)

joe.deposit(2000)


joy.freez(joe)



joe.withdraw(2000)

Divine Ijiga
10:51 AM (8 minutes ago)
to Miracle

import random

class BankAccount:
    promo_prize = 2000

    def __init__(self, name, amt, phone, email, hasPromo=False):
        if hasPromo:
            amt += self.promo_prize

        self.account_name = name
        self.balance = amt
        self.phone = phone
        self.email = email
        self.acctNumber = random.randint(3000000009, 9000000001)


    def send_sms(self, message):
        """Simulate sending SMS"""
        print(f" SMS to {self.phone}: {message}")

    def send_email(self, message):
        """Simulate sending Email"""
        print(f" Email to {self.email}: {message}")

   
    def accountBal(self, number):
        """Deposit money"""
        self.balance += number
        msg = f"Deposit of {number} successful. Balance: {self.balance}"
        self.send_sms(msg)
        self.send_email(msg)
        return msg

    def withdraw(self, money):
        if self.balance >= money:
            self.balance -= money
            msg = f"Withdrawal of {money} successful. Balance: {self.balance}"
            self.send_sms(msg)
            self.send_email(msg)
            return msg
        return "Insufficient funds"

    def transfer(self, recipient, amt_to_send):
        """Send money to another account"""
        if self.balance >= amt_to_send:
            self.balance -= amt_to_send
            recipient.balance += amt_to_send
            msg = (f"Transfer of {amt_to_send} to {recipient.account_name} successful. "
                   f"Balance: {self.balance}")
            self.send_sms(msg)
            self.send_email(msg)
            return msg
        return "Insufficient funds"
