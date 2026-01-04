def sort_dict(d, by='key', order='asc'):
  if by == 'key':
    sorted_d = dict(sorted(d.items()))
  elif by == 'value':
    sorted_d = dict(sorted(d.items(), key=lambda x: x[1]))
  else:
    raise ValueError("Invalid', Use 'key' or 'value'.")
 
  if order == 'desc':
    sorted_d = dict(reversed(sorted_d.items()))
 
  return sorted_d
 
d = {"C": 3, "B": 2, "A": 1}
 
print(sort_dict(d, by='key', order='asc'))  
print(sort_dict(d, by='value', order='desc'))