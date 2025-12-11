while True:
    a_input = input("Enter the input Number: ")
    try:
        a = int(a_input)
   
    except ValueError:
        print(f"{a_input} is not an integer")

    odd_arr = []

    for i in range(1, a):
        if i % 2 != 0:
            odd_arr.append(i)

    if len(odd_arr)==0:
        print("there is no values")
    else:
        print(odd_arr)






            

