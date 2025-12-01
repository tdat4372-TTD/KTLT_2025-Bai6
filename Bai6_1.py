print("Sinh vien: Tran Tien Dat")
print("Ma so SV : 245752021610015")
print("###########################")
#################################
class Circle(object):
    def __init__(self, r):
        self.radius = r

    def area(self):
        return self.radius**2 * 3.14
aCircle = Circle(2)
print (aCircle.area())
