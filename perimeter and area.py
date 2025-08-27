shape=input("enter the shape(square, rectangle, circle, parralellogram or rhombus): ")

if shape=="square" :
    side=float(input("please, enter the length of its side: "))
    need=input("what do you need(perimeter,area or both): ")
    print(" ")
    if need=="perimeter" :
        result=4*side
        print("perimeter of the square: ",result)
    elif need=="area" :
        result=side**2
        print("area of the square: ",result)
    elif need=="both" :
        result=4*side
        result2=side**2
        print("perimeter of the square: ",result)
        print("area of the square: ",result2)
    else :
        print("ERROR!!!")

elif shape=="rectangle" :
    l=float(input("please, enter the length of the rectangle: "))
    b=float(input("please, enter the breadth of the rectangle: "))
    need=input("what do you need(perimeter,area or both): ")
    print(" ")
    if need=="perimeter" :
        result=2*(l+b)
        print("perimeter of the rectangle: ",result)
    elif need=="area" :
        result=l*b
        print("area of the rectangle: ",result)
    elif need=="both" :
        result=2*(l+b)
        result2=l*b
        print("perimeter of the rectangle: ",result)
        print("area of the rectangle: ",result2)
    else :
        print("ERROR!!!")

elif shape=="circle" :
    pie=22/7
    r=float(input("please, enter the radius of the circle: "))
    need=input("what do you need(circumference,diameter,area or all): ")
    print(" ")
    if need=="circumference" :
        result=2*pie*r
        print("circumference of the circle: ",result)
    elif need=="area" :
        result=pie*r**2
        print("area of the circle: ",result)
    elif need=="diameter" :
        result=r*2
        print("diameter of the circle: ",result)
    elif need=="all" :
        result=2*pie*r
        result2=pie*r**2
        result3=r*2
        print("circumference of the circle: ",result)
        print("area of the circle: ",result2)
        print("diameter of the circle: ",result3)
    else :
        print("ERROR!!!")

elif shape=="parallelogram" :
    need=input("what do you need(perimeter,area or both): ")
    if need=="perimeter" :
        l=float(input("please, enter the length of the parallelogram: "))
        b=float(input("please, enter the breadth of the parallelogram: "))
        print(" ")
        result=2*(l+b)
        print("perimeter of the parallelogram: ",result)
    elif need=="area" :
        h=float(input("please, enter the height of the parallelogram: "))
        ba=float(input("please, enter the base of the parallelogram: "))
        print(" ")
        result=h*ba
        print("area of the parallelogram: ",result)
    elif need=="both" :
        l=float(input("please, enter the length of the parallelogram: "))
        b=float(input("please, enter the breadth of the parallelogram: "))
        h=float(input("please, enter the height of the parallelogram: "))
        ba=float(input("please, enter the base of the parallelogram: "))
        print(" ")
        result=2*(l+b)
        result2=h*ba
        print("perimeter of the parallelogram: ",result)
        print("area of the parallelogram: ",result2)
    else :
        print("ERROR!!!")

elif shape=="rhombus" :
    need=input("what do you need(perimeter,area or both): ")
    if need=="perimeter" :
        side=float(input("please, enter the length of its side: "))
        print(" ")
        result=4*side
        print("perimeter of the rhombus: ",result)
    elif need=="area" :
        h=float(input("please, enter the height of the rhombus: "))
        ba=float(input("please, enter the base of the rhombus: "))
        print(" ")
        result=h*ba
        print("area of the rhombus: ",result)
    elif need=="both" :
        side=float(input("please, enter the length of its side: "))
        h=float(input("please, enter the height of the rhombus: "))
        ba=float(input("please, enter the base of the rhombus: "))
        print(" ")
        result=4*side
        result2=h*ba
        print("perimeter of the rhombus: ",result)
        print("area of the rhombus: ",result2)
    else :
        print("ERROR!!!")
else :
    print("ERROR!!!, no shape like this")