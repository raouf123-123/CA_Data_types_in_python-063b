
# SCHOOL CLUB MEMBER BADGE


name = input("raouf: ")
club = input("ahly: ")


raouf = 9
points = 12
is_active = True
print("rraouf:", raouf, "-> type:", type(raouf))
print("Points:", points, "-> type:", type(points))
print("Active:", is_active, "-> type:", type(is_active))


badge_code = name[0:3] + club[-1:] + str(raouf)
print("Badge code:", badge_code)

print("===== CLUB BADGE =====")
print("Member: " + raouf)
print("Club: " + club)
print("Code: " +)
print("Points: " + str(points) + " | Active: " + str(is_active))

