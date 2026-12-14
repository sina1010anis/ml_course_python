class MyClass():
	def __init__(self, p1):
		self.p1 = p1
	def myTets(self):
		print("Hi: ", self.p1)

class Book(MyClass):
	def __init__(self):
		pass
	def show(self):
		s = MyClass.p1+" Child"
		return s


c = MyClass("Hello")

b = Book()

b.show()

