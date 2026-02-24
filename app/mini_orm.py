

class BaseModel:

    def __init__(self, table_name: str, columns: dict, connection):
        self.table_name = table_name
        self.columns = columns
        self.connection = connection

    def get_one(self, id: int):
        with self.connection.cursor() as cursor:
            cursor.execute(
                f"SELECT * FROM {self.table_name} WHERE id = %s LIMIT 1", (id,)
            )

            return cursor.fetchone()

    def get_all(self):
        with self.connection.cursor() as cursor:
            cursor.execute(
                f"SELECT * FROM {self.table_name}"
            )

            return cursor.fetchall()

    def get_limit(self, limit: int):
        with self.connection.cursor() as cursor:
            cursor.execute(
                f"SELECT * FROM {self.table_name} LIMIT %s", (limit,)
            )

            return cursor.fetchall()

    def filter_by(self, filters: dict):
        cond = []
        values = []

        for key, value in filters.items():
            cond.append(f"{key} = %s")
            values.append(value)

        joined_filters = " AND ".join(cond)

        with self.connection.cursor() as cursor:
            cursor.execute(
                f"SELECT * FROM {self.table_name} "
                f"WHERE {joined_filters}", tuple(values)
            )

            return cursor.fetchall()

    def add_new_one(self, data: dict):
        columns = ", ".join(data.keys())
        placeholders = ", ".join(["%s"] * len(data))
        values = tuple(data.values())

        with self.connection.cursor() as cursor:
            cursor.execute(
                f"INSERT INTO {self.table_name} ({columns}) "
                f"VALUES ({placeholders})", values
            )

            self.connection.commit()

    def update(self, data: dict, id: int):
        values = tuple(data.values())

        with self.connection.cursor() as cursor:
            cursor.execute(
                f"UPDATE {self.table_name} SET " +
                ", ".join([f"{k} = %s" for k in data.keys()]) +
                " WHERE id = %s",
                values + (id,)
            )

            self.connection.commit()

    def delete(self, id: int):
        with self.connection.cursor() as cursor:
            cursor.execute(
                f"DELETE FROM {self.table_name} WHERE id = %s", (id,)
            )

            self.connection.commit()

    def __str__(self):
        return (f"Table = {self.table_name}, "
                f"Columns = {[list(self.columns.keys())]}")
