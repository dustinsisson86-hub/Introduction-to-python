invited_friends={'Alex','Sam','Leo','Mina'}
rsvped={'Mina','Sam','Jordan'}

# prints united invite
print('Everyone whos invited:')
print(invited_friends|rsvped)

#who say their going(rsvped)
print('\nEveryone who said their going:')
print(rsvped)

# havent replied yet(difference)
print('\nThose who havent replied:')
print(invited_friends-rsvped)

# 2 new names
invited_friends.add('Emma')
invited_friends.add('Jake')

print('\nUpdated invited friends:')
print(invited_friends)

#1 canceled
rsvped.remove('Jordan')
print('\nUpdated rsvps after canceled:')
print(rsvped)

# how many total attending
print("\nTotal confirmed guests attending:", len(rsvped))

# is Leo still coming
if "Leo" in rsvped:
    print("Leo is coming to the party!")
else:
    print("Leo hasn't confirmed yet or isn't coming.")
    