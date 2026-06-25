class myclass:
    def __init__(self):
        self.public_attribute="i'm a public attribute"
        self.protected_attribute="i'm a protected attribute"
        self.private_attribute="i'm a private attribute"
    def public_method(self):
        print("i'm a public method")
    def protected_method(self):
        print("i'm a protected method")
    def private_method(self):
        print("i'm a private method")
obj=myclass()
print(obj.public_attribute)
obj.public_method()
print(obj.protected_attribute)
obj.protected_method()
print(obj.private_attribute)
obj.private_method()
