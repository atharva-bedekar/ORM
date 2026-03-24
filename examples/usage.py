from app.models import User, Post
#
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
#
#
# # u = User.get(2)
# # u.name = "Doug"
# # u.update()
# # for i in User.filter():
# #     print(i.name)
# # u.delete()
# # for i in User.filter():
# #     print(i.name)
#
# # User.create_table()
# Post.create_table()
#
# u = User(name="Doug", address="Baker", number=12)
# u.save()
#
# p = Post(title="Hello", author=u)
# p1 = Post(title="2nd", author=u1)
# p2 = Post(title="3rd", author=u2)
# p3 = Post(title="4th", author=u2)
# p4 = Post(title="5th", author=u)
#
# p.save()
# p1.save()
# p2.save()
# p3.save()
# p4.save()

# cursor = Post.filter(author = 3)
# for entry in cursor:
# print(entry.title)

u = User.get(3)
print(u.posts)