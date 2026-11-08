"""
return the reverse of a ll

initial thoughts are:
- traverse the list
  starting from head
  make a new list that connects each new node to the last
  ie if we have 1 then connect 2 to 1 then 3 to 2 and so on,
  that would successfully reverse the list



while loop
copy node as head
connect new node to head and rename lastest node as head
keep going till pointer of initial ll is null
"""
pointer = head
new_head = pointer.copy()


while pointer and pointer.next:
    pointer = pointer.next
    temp_p = pointer.copy()
    temp_p.next = new_head

return temp_p
