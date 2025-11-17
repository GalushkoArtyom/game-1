from Section import Section
class Person:
    __section = set()

    def __init__(self,fio,phone):
        self.__fio = fio
        self.__phone = phone
    def __str__(self):
        if len(self.__section) == 0:
            return(f'fio: {self.__fio} | phone: {self.__phone}')
        else:
            return(f'fio: {self.__fio} | phone: {self.__phone} | {self.__section}')
    @property
    def fio (self):
        return self.__fio

    @fio.setter
    def fio (self, value):
        self.__fio=value
    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value):
        self.__phone = value

    def add_section(self, value):
        if isinstance(value, Section):
            self.__section.add(value)


    def del_section(self, section_name):
        for i in self.__section:
            if i.section_name == section_name:
                self.__section.discard(i)
                break




if __name__ == '__main__':
    person = Person('Andruha', 12563)
    person.add_section("футбол")
    print(person)

