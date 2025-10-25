# oop
# class Gm:
#     TITLE="Uz avto motors"
#     BALANCE=100
#
#     def __init__(self,title,color='white'):
#         self.title=title
#         self.color=color
#
#
# obj=Gm('matiz ravon',)
# new=Gm('nexia 3','stalnoy')
# obj2='salom'
# print(obj.__dict__)
# print(obj.title)
# print(new.title)
# print(obj.TITLE)
# print(new.TITLE)
# print(new.BALANCE)
# print(obj.BALANCE)
# # print(obj)
# print(new)

# ism='ali'
# name='vali'
# print(id(ism))
# print(id(name))


class Person:
    IRQ = "mangaloid"

    def __init__(self, name, age):  # datslabki qiymatlar
        self.ism = name
        self.yosh = age

    def info(self):
        return f"ismi {self.ism} yoshi {self.yosh} yili {2025-self.yosh}"

    def name_upper(self):
        return self.ism.upper()

    def update_ism(self,new_ism):
        self.ism=new_ism

    def update_age(self,n):
        if self.yosh>n:
            self.yosh=n
        else:
            print("18 dan kichik bolish mumkin emas")


person1 = Person('ali', 20)
person2 = Person('vali', 30)
person1.update_age(19)
print(person1.info())
# person1.update_ism('bobur')
# print(person1.info())
# print(person2, person1)
# print(person1.name_upper())
# print(person2.name_upper())
# person1.ism='jobir'
# print(person1.ism)
# print(person1.info())