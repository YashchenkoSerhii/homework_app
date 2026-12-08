READ = 1
WRITE = 2
EXECUTE = 4
user_permissions = 0

print("Початковий стан:", user_permissions, bin(user_permissions))

user_permissions |= READ | WRITE
print("Після надання READ і WRITE:", user_permissions, bin(user_permissions))

can_execute = bool(user_permissions & EXECUTE)
print("can_execute:", can_execute)

user_permissions &= ~WRITE
print("Після вилучення WRITE:", user_permissions, bin(user_permissions))

user_permissions ^= READ
print("Після перемикання READ:", user_permissions, bin(user_permissions))
