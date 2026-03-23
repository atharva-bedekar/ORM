from app.models import User

# u = User()
# u.name = "Alice"
# u.address = "Paris"
# u.number = 120002002
#
# u1 = User()
# u1.name = "Bob"
# u1.address = "Paris"
# u1.number = 1200002
#
# u2 = User()
#
# u2.name = "Charlie"
# u2.address = "Mumbai"
# u2.number = 1002002
#
# print(User.create_table())
# u.save()
# u1.save()
# u2.save()
# print(User.filter(id=2)[0].name)


u = User.get(2)
u.name = "Doug"
u.update()
for i in User.filter():
    print(i.name)
u.delete()
for i in User.filter():
    print(i.name)