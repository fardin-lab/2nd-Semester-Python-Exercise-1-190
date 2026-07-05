list1 = [5,10,20,]
list2 = [5,10,20,]
list3 = list1

print("list1 == list2: [Same value...? ]-> ",list1 == list2)
print("list1 is list2: [same memory object...?]->",list1 is list2 )
print("lis1 is list3: [smae memory object...?]->", list1 is list3 )
print("list1 is not list2:[not same memory object...?]->",list1 is not list2 )

print("id(list1)->",id (list1))
print("id(list2)->",id (list2))
print("id(list3)->",id (list3))