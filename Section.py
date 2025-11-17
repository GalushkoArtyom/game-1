class Section:
    def __init__(self, name, max_person):
        self.__name = name
        self.__max_person = max_person
    def __str__(self):
        return(f'name: {self.__name} | max person: {self.__max_person}')