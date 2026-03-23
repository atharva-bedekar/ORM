from orm.fields import CharField, IntField, Field
from orm.db import conn

class Model:
    def __init__(self, **kwargs):
        self.id = None
        for key, value in kwargs.items():
            setattr(self, key, value)

    def __init_subclass__(cls, **kwargs):
        cls._fields = {}
        super().__init_subclass__(**kwargs)
        for key, item in cls.__dict__.items():
            if isinstance(item, Field):
                cls._fields[key] = item

    @classmethod
    def create_table(cls):
        table_name = cls.__name__
        fields = []
        for key, item in cls._fields.items():
            fields.append(f"{key} {item.sql_type}")
        sql_str = f"CREATE TABLE IF NOT EXISTS {table_name} (id INTEGER PRIMARY KEY AUTOINCREMENT, " + ", ".join(fields) + ")"
        conn.execute(sql_str)
        conn.commit()

    @classmethod
    def filter(cls, **kwargs):
        for key in kwargs:
            if key not in cls._fields and key != "id":
                raise ValueError(f"{key} is not a valid field on {cls.__name__}")

        table_name = cls.__name__
        sql_str = ""
        cursor = []
        if len(kwargs) == 0:
            sql_str = f"SELECT * FROM {table_name}"
            cursor = conn.execute(sql_str)
        else:
            columns = [str(key) for key in kwargs.keys()]
            for i in range(len(columns)):
                columns[i] = f"{columns[i]} = ?"
            sql_str = f"SELECT * FROM {table_name} WHERE {" AND ".join(columns)}"
            values = tuple(kwargs.values())
            cursor = conn.execute(sql_str, values)

        results = cursor.fetchall()
        if len(results) == 0:
            return results
        else:
            results = cls._fetch_objects(results)
            return results

    @classmethod
    def get(cls, id):
        if not id:
            return None
        table_name = cls.__name__
        sql_str = f"SELECT * FROM {table_name} WHERE id=?"
        cursor = conn.execute(sql_str, (id,))
        entry = cursor.fetchone()
        if not entry:
            raise ValueError(f"No {cls.__name__} with id={id} found")
        params = {key:value for key, value in zip(cls._fields, entry[1:])}
        obj = cls(**params)
        obj.id = entry[0]
        return obj


    @classmethod
    def _fetch_objects(cls, fetch: list):
        objs = []
        for i in fetch:
            id_val = i[0]
            params = {key:value for key, value in zip(list(cls._fields.keys()), i[1:])}
            obj = cls(**params)
            obj.id = id_val
            objs.append(obj)
        return objs

    def save(self):
        table_name = self.__class__.__name__
        columns = ", ".join(self._fields.keys())
        values = tuple(getattr(self, key) for key in self._fields.keys())
        placeholder = ", ".join(["?"] * len(self._fields))

        sql_str = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholder})"
        cursor = conn.execute(sql_str, values)
        conn.commit()
        self.id = cursor.lastrowid

    def update(self):
        if not self.id:
            raise ValueError("Cannot update entry that does not exist. Use save instead")

        columns = ", ".join([f"{key} = ?" for key in self._fields.keys()])
        sql_str = f"UPDATE {self.__class__.__name__} SET {columns} WHERE id=?"
        values = list(getattr(self, key) for key in self._fields.keys())
        values.append(self.id)
        cursor = conn.execute(sql_str, values)
        conn.commit()

    def delete(self):
        if not self.id:
            raise ValueError("Cannot delete entry that does not exist.")
        sql_str = f"DELETE FROM {self.__class__.__name__} WHERE id = ?"
        conn.execute(sql_str, (self.id, ))
        conn.commit()