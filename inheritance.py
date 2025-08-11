#1. Single Inheritance

class Animal:
    def speak(self):
        print("Animals make sounds")

class Dog(Animal):
    def bark(self):
        print("Dog barks: Woof!")

d = Dog()
d.speak()
d.bark()


#2. Multiple Inheritance

class Father:
    def skill(self):
        print("Father: Driving")

class Mother:
    def talent(self):
        print("Mother: Cooking")

class Child(Father, Mother):
    def hobby(self):
        print("Child: Painting")

c = Child()
c.skill()
c.talent()
c.hobby()


#3. Multilevel Inheritance

class Grandparent:
    def wisdom(self):
        print("Grandparent shares wisdom")

class Parent(Grandparent):
    def guide(self):
        print("Parent guides child")

class Child(Parent):
    def play(self):
        print("Child plays")

c = Child()
c.wisdom()
c.guide()
c.play()


#4. Hierarchical Inheritance

class Parent:
    def care(self):
        print("Parent cares for children")

class Son(Parent):
    def play_cricket(self):
        print("Son plays cricket")

class Daughter(Parent):
    def dance(self):
        print("Daughter dances")

s = Son()
d = Daughter()

s.care()
s.play_cricket()

d.care()
d.dance()


#5. Hybrid Inheritance

class School:
    def location(self):
        print("School is in city")

class Teacher(School):
    def teach(self):
        print("Teacher teaches students")

class Sports:
    def play(self):
        print("Playing sports")

class Student(Teacher, Sports):
    def study(self):
        print("Student studies")

st = Student()
st.location()
st.teach()
st.play()
st.study()
