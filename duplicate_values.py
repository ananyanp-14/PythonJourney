some_list=['a','a','d','d','u','i','o','o','p','p','y']
some_list.sort()
duplicate=[]
for i in some_list:
    if some_list.count(i)>1:
        if i not in duplicate:
           duplicate.append(i)
print(duplicate)