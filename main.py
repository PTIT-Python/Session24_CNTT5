class Person:    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    @staticmethod
    def validate_name_input(name_input: str):
        if not name_input.strip():
            raise ValueError("Tên mới không được rỗng")
        
        value_without_space = name_input.replace(" ", "")
        if not value_without_space.isalpha():
            raise ValueError("Tên không được chứa ký tự đặc biệt hoặc số")
    
    def update_person_name(self, value: str):
        self.validate_name_input(value)

        self.name = value
    
    def __call__(self, param1, param2):
        # Gọi hàm 1
        # Làm cái gì đó
        # Gọi hàm 2
        # Return về gì đó
        print("Gọi class nè")

user_1 = Person("Nguyen Van A", 25)
user_2 = Person("Nguyen Van B", 26)
user_3 = Person("Nguyen Van C", 27)
user_4 = Person("Nguyen Van D", 28)
user_5 = Person("Nguyen Van E", 29)
user_6 = Person("Nguyen Van F", 30)

user_1()

# print(user_1.get_person_name(user_1.name))

# print(user_1.name)
# print(user_2.name)
# print(user_3.name)
# print(user_4.name)
# print(user_5.name)
# print(user_6.name)

# print(user_1.type)
# print(user_2.type)
# print(user_3.type)
# print(user_4.type)
# print(user_5.type)
# print(user_6.type)

# user_1.update_person_name("Trần Thị C")
