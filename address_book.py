from collections import UserDict

PHONE_LEN = 10


class Field:
    def __init__(self, value: str) -> None:
        self.value = value

    def __str__(self) -> str:
        return str(self.value)


class Name(Field):
    def __init__(self, value: str) -> None:
        cleaned_value = value.strip()
        if not cleaned_value:
            raise ValueError("Ім'я не може бути порожнім")
        super().__init__(cleaned_value)


class Phone(Field):
    def __init__(self, value: str) -> None:
        if len(value) != PHONE_LEN or not value.isdigit():
            raise ValueError(
                f"Неправильний номер: {value}. Номер має складатися рівно з {PHONE_LEN} цифр"
            )
        super().__init__(value)


class Record:
    def __init__(self, name: str) -> None:
        self.name = Name(name)
        self.phones: list[Phone] = []

    def find_phone(self, phone: str) -> Phone | None:
        return next((found for found in self.phones if found.value == phone), None)

    def add_phone(self, phone: str) -> None:
        new_phone = Phone(phone)
        if self.find_phone(new_phone.value) is not None:
            raise ValueError(
                f"Номер {new_phone} вже існує в контакті {self.name.value}"
            )
        self.phones.append(new_phone)

    def remove_phone(self, phone: str) -> None:
        found = self.find_phone(phone)
        if found is None:
            raise ValueError(f"Номер {phone} не знайдено в контакті {self.name.value}")
        self.phones.remove(found)

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        old = self.find_phone(old_phone)
        if old is None:
            raise ValueError(
                f"Номер {old_phone} не знайдено в контакті {self.name.value}"
            )

        new = Phone(new_phone)
        if self.find_phone(new.value) is not None:
            raise ValueError(f"Номер {new} вже існує в контакті {self.name.value}")

        index = self.phones.index(old)
        self.phones[index] = new

    def __str__(self) -> str:
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    def add_record(self, record: Record) -> None:
        self.data[record.name.value] = record

    def find(self, name: str) -> Record | None:
        return self.data.get(name)

    def delete(self, name: str) -> None:
        if name not in self.data:
            raise ValueError(f"Контакт {name} не знайдено")
        self.data.pop(name)

    def __str__(self) -> str:
        if not self.data:
            return "Адресна книга порожня"
        records_str = [str(record) for record in self.data.values()]
        return "\n".join(records_str)


if __name__ == "__main__":
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    print(book)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    assert john is not None
    john.edit_phone("1234567890", "1112223333")
    print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

    # Пошук конкретного телефону у записі John
    found_phone = john.find_phone("5555555555")
    print(f"{john.name}: {found_phone}")  # Виведення: John: 5555555555

    # Видалення запису Jane
    book.delete("Jane")
    print(book)
    print(book.find("Nobody"))
