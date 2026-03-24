class Field:
    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__[self.name]

    def __set_name__(self, owner, name):
        self.name = name

    @property
    def column_name(self):
        return self.name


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


class ForeignKey(Field):
    sql_type = "INTEGER"
    def __init__(self, table):
        self.to = table


    def __set_name__(self, owner, name):
        self.name = f"{name}_id"
        self.field_name = name
        reverse_name = f"{owner.__name__.lower()}s"  # "posts"
        setattr(self.to, reverse_name, ReverseRelation(owner, self.name))

    def __set__(self, instance, value):
        if isinstance(value, int):
            # raw id coming from DB reconstruction
            instance.__dict__[self.name] = value
        elif value is None:
            instance.__dict__[self.name] = None
        else:
            # model instance coming from user code
            if not value.id:
                raise ValueError(f"Entry does not exist in table {self.to}")
            instance.__dict__[self.name] = value.id

    def __get__(self, instance, owner):
        if instance is None:
            return self
        stored_id = instance.__dict__.get(self.name)
        if stored_id is None:
            return None
        return self.to.get(stored_id)

class ReverseRelation:
    def __init__(self, to, field_name):
        self.to = to
        self.field_name = field_name

    def __get__(self, instance, owner):
        if instance is None:
            return self

        return self.to.filter(**{self.field_name: instance.id})
