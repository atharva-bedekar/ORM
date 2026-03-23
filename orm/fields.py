class Field:
    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__[self.name]

    def __set_name__(self, owner, name):
        self.name = name


class CharField(Field):
    sql_type = "TEXT"

    def __set__(self, instance, value):
        if isinstance(value, str):
            instance.__dict__[self.name] = value
        else:
            raise ValueError("Input is not a string")


class IntField(Field):
    sql_type = "INTEGER"

    def __set__(self, instance, value):
        if isinstance(value, int):
            instance.__dict__[self.name] = value
        else:
            raise ValueError("Input is not integer")

class BooleanField(Field):
    sql_type = "BOOLEAN"

    def __set__(self, instance, value):
        if isinstance(value, bool) or value in {0, 1}:
            instance.__dict__[self.name] = bool(value)
        else:
            raise ValueError("Input is not True/False or 0/1")


class FloatField(Field):
    sql_type = "REAL"

    def __set__(self, instance, value):
        if isinstance(value, (int, float)):
            instance.__dict__[self.name] = value
        else:
            raise ValueError("Input is not float/double")

