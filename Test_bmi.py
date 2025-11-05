import Lab2.Lab2 as bmi

def test_bmi_normal_weight():
    print("Normal Weight")
def test_bmi_over_weight():
    print("Overweight")
def test_bmi_under_weight():
    print("Underweight")

def main():
    if(bmi<18.5):
        test_bmi_under_weight
    elif(bmi>25.0):
        test_bmi_over_weight
    else:
        test_bmi_normal_weight

if __name__=="__main__":
    main()