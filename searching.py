element = input("Enter the element:")

list = ['red', 'blue', 'black',  'sweta', 'xyz', '7']

if element  in list:
    print(f"element{element} found at position {list.index(element)+1}")

else:
    print("element not found")
