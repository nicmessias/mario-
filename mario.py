def pyramid():
    pyramid_height = int(input("Select pyramid`s height: "))
    if pyramid_height > 0:
        # range starts at 1 and goes up to pyramid_height
        for i in range(1, pyramid_height + 1):
            # Calculate spaces: Total height minus the current row number
            spaces = " " * (pyramid_height - i)
            
            # Calculate hashes: Current row number
            hashes = "#" * i
            
            # Concatenate them and print
            # print() handles the \n automatically at the end of each loop
            print(spaces + hashes)
    else: 
        print("Please select a valid height for the pyramid (>0)")


pyramid()
