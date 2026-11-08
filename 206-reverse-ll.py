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
new_head = None
curr = head

while curr:
    
    c_node = copy.copy(curr)
    c_node.next = new_head
    new_head = c_node
    curr = curr.next



return new_head
