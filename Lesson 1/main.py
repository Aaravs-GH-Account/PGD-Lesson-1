#OOPS-Object Oriented Programming Structure
# Class - blueprint of an object, which has properties and functions of an object
# Objects-instance of a class

class Student():

    def __init__(self, name, dob, grade, hobby):
            self.name=name
            self.dob=dob
            self.grade=grade
            self.hobby=hobby
            self.intro=""

    def showDetails(self):
          print('The details of the student are: ')
          print('Name: ',self.name)
          print('D.O.B.: ',self.dob)
          print('Grade: ',self.grade)
          print('Hobby: ',self.hobby)

    def introStudent(self):
          self.intro=input('Tell me one secret about yourself.')
          print(self.intro)

#objects
s1=Student('Bob','1/4/2015',5,'Piano')
s1.showDetails()
s1.introStudent()

s2=Student('Joe','2/15/2013',7,'Baseball')
s2.showDetails()
s2.introStudent()

s3=Student('Anne','4/19/2018',3,'Cricket')
s3.showDetails()
s3.introStudent()
