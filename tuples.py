num = (1,2,3,4,5)
print(num[0])

stud_name = ("abi","ashik","bob","catlyn","dhoni")
print(stud_name[-1])

n=(10,20,30,40)
print(len(n))

country_name = ("india","pakistan",'china' "japan")
print(country_name.count("india"))

values = (3,5,8,9,10,24)
print(max(values))

numb = (1,5,2,5,3)
print(numb.count(5))

tuple1 = (1,2)
tuple2 = (3,4)
print(list(zip(tuple1,tuple2)))

anim_name =("cat","dog","lion","tiger","bear")
print(sorted(anim_name))

lang =("python","java","c++")
print(lang.index("java"))

number = (10,20,30)
print(list(number))

#set questions

my_set = {"Mumbai","Chennai"}
print(my_set)

my_set.add("Delhi")
print(my_set)

sub ={"maths","science","physics","computer"}
sub.remove("science")
print(sub)

value = {10,20,30,40,50}
print(value.intersection({50}))

set1 = {1,2,3}
set2 = {3,4,5}
print(set1|set2)

set3 = {1,2,3}
set4 ={2,3,4}
print(set3&set4)

mob_brand = {"moto","samsung","apple"}
print(len(mob_brand))

mob_brand.clear()
print(mob_brand)

val = [1,2,2,3,3,4]
print(set(val))

#Dictionary 
dic = {"name":"abi","age":12}
print(dic)

stu = {"name":"abi","class":2,"age":7}
print(stu["name"])

marks = {"python":98,"java":80,"c++":90}
print(marks.keys())

marks["city"]="Delhi"
print(marks)

m = {'a':10,'b':20}
m.update({'b':50})
print(m)

dic.pop("age")
print(dic)

emp ={"name":"sankar","age":35,'salary':50000}
print(emp.values())

print(emp.get("salary"))

print(len(emp))

stu.update(marks)
print(stu)

