def Area(a):
    result = 0
    result = (a * a)
    return result

def Parameter(a):
    result = 0
    result = (4 * a)
    return result

def Square():
    len = float(input("Enter length of Square : "))
    Sq_Area = Area(len)
    Sq_para = Parameter(len)

    print("Area of square : ", Sq_Area)
    print("Parameter of Square : ", Sq_para)

Square()


