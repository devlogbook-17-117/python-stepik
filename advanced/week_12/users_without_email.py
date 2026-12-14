# Print names of users without an email, in alphabetical order

result = [dictionary['name'] for dictionary in users if 'email' not in dictionary or dictionary['email'] == '']
print(*sorted(result))