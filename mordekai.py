
print("UKOBUKEYE Mordekai Developer👌♂️💪")
names=str(input("Enter your names"))
trade=str(input("Enter your trade"))
level=int(input("Enter level"))
marks=int(input("Enter marks"))
class_name=str(input("Enter class name"))

if marks>=90 and marks<=100:
    print(f"{names}")
    print(f"{trade}")
    print(f"{level}")
    print(f"{marks}")
    print(f"{class_name}")
    print("grade:A")
elif marks>=80 and marks<=100:
    print(f"{names}")
    print(f"{trade}")
    print(f"{level}")
    print(f"{marks}")
    print(f"{class_name}")
    print("grade:B")
elif marks>=75 and marks<=100:
    print(f"{names}")
    print(f"{trade}")
    print(f"{level}")
    print(f"{marks}")
    print(f"{class_name}")
    print("grade:C")

elif marks>=70 and marks<=100:
    print(f"{names}")
    print(f"{trade}")
    print(f"{level}")
    print(f"{marks}")
    print(f"{class_name}")
    print("grade:D")
elif marks>=50 and marks<=100:
    print(f"{names}")
    print(f"{trade}")
    print(f"{level}")
    print(f"{marks}")
    print(f"{class_name}")
    print("grade:E")
elif marks>=100:
    print("error to collect marks make re_assessment")
else:
    print("Fail")