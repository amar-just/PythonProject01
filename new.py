'''this is added by other person'''

name = "amar jujgar"
v = ""
result = ''
for i in name.split():
    for item in i:
        result = item + result
    v+= result + ' '
print(result)
# print(result.strip())
