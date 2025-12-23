class verifications:
    def not_empthy(_list):
        if not _list:
            print("There are not students registered\n")
            return False
        else:
            return True
    
    def possitive_number(number):
        if (number) > 0:
            return True
        else:
            return False
        
class students:
    def registation(_list,name,age,grade):
        if verifications.possitive_number(grade) and verifications.possitive_number(age):
            _list.append({"name":name,"age":age,"grade":grade})
            print("Sucessfully added\n")
        else:
            print("Please enter a possitive number\n")
    
    def show(_list,specific,key,value):
        e = 0
        for i in range(len(_list)):
            if specific:
                if _list[i][key] == value:
                    print(f"Name: {_list[i]["name"]} | Age: {_list[i]["age"]} | Grade: {_list[i]["grade"]}")
                    e += 1
            else:
                print(f"Name: {_list[i]["name"]} | Age: {_list[i]["age"]} | Grade: {_list[i]["grade"]}")
                e += 1
        if e == 0:
            print("Not finded")

    def average(_list):
        sum = 0
        counter = 0
        for i in range(len(_list)):
            sum += _list[i]["grade"]
            counter += 1
        print(f"General average is the {sum / counter}\n")
