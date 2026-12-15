import sqlite3
import pathlib
import shutil
import datetime
import csv


class database:

    
    def __init__(self, base_path: str): 
        self.base_path = pathlib.Path(base_path)
        self.base_path.mkdir(exist_ok=True)
        self.conn = None


    def create_file(self, name: str):
        path = self.base_path / f"{name}.db"
        sqlite3.connect(path).close()


    def connect(self, name: str):
        path = self.base_path / f"{name}.db"
        if not path.exists():
            raise FileExistsError("database file not found")
        self.conn = sqlite3.connect(path)


    def delete_file(self, name: str):
        path = self.base_path / f"{name}.db"
        if path.exists():
            path.unlink()

    def show_files(self):
        return [f.name for f in self.base_path.glob("*.db")]



    TYPE_MAP = { 
            int : "INTEGER",
            str : "TEXT",
            float : "REAL",
            bool : "INTEGER",
            datetime.date : "DATE",
            datetime.datetime :"TIMESTAMP",
            "date" : "DATE",
            "now" : "TIMESTAMP"
    }
    


    def create_table(self, table_name: str, **columns):
        cols = []
        for col, tp in columns.items():
            constraints = []
            
      
            if isinstance(tp, tuple):
                base_type = tp[0]
            
                extra_args = [arg.lower() if isinstance(arg, str) else arg for arg in tp[1:]]
                
                sql_type = self.TYPE_MAP.get(base_type, "TEXT")
                
                if "auto" in extra_args:
                    constraints.append("PRIMARY KEY AUTOINCREMENT")
                
                if "now" in extra_args or "timestamp" in extra_args:

                    constraints.append("DEFAULT CURRENT_TIMESTAMP")
                
                if "null" in extra_args:
                    pass 
                elif "not null" in extra_args or "not_null" in extra_args:
                    constraints.append("NOT NULL")
            else:
                sql_type = self.TYPE_MAP.get(tp, "TEXT")
            
            col_def = f"{col} {sql_type}"
            if constraints:
                col_def += " " + " ".join(constraints)
            cols.append(col_def)
            
        sql = f"CREATE TABLE IF NOT EXISTS {table_name} ({','.join(cols)})"
        self.conn.execute(sql)
        self.conn.commit()






    def drop_table(self, name: str):
        self.conn.execute(f"DROP TABLE IF EXISTS {name}")
        self.conn.commit()





    def show_tables(self):
        cur = self.conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
        return [r[0] for r in cur.fetchall()]
    



    
    def insert(self, table: str, **data):
        if not data:
            
            sql = f"INSERT INTO {table} DEFAULT VALUES"
            self.conn.execute(sql)
        else:
            keys = ", ".join(data.keys())
            placeholders = ", ".join("?" for _ in data)
            sql = f"INSERT INTO {table} ({keys}) VALUES ({placeholders})"
            self.conn.execute(sql, tuple(data.values()))
        self.conn.commit()





    def delete(self, table: str, **where):
        cond = " AND ".join(f"{k}=?" for k in where)
        sql = f"DELETE FROM {table} WHERE {cond}"
        self.conn.execute(sql, tuple(where.values()))
        self.conn.commit()






    def select_all(self, table: str):
        return self.conn.execute(f'SELECT * FROM {table}').fetchall()
    
    



    def select_columns(self, table: str, *columns):
        cols = ", ".join(columns)
        return self.conn.execute(f"SELECT {cols} FROM {table}").fetchall()
    




    def search(self, table: str, **where):
        cond = " AND ".join(f"{k}=?" for k in where)
        sql = f"SELECT * FROM {table} WHERE {cond} LIMIT 10"
        return self.conn.execute(sql, tuple(where.values())).fetchall() 
    




    def info_table(self, table_name: str):
        sql = f"PRAGMA table_info({table_name})"
        return self.conn.execute(sql).fetchall()
    




    def close(self):
        if self.conn:
            self.conn.close()
            self.conn = None


    def update(self, table: str, where: dict, **data):
        if not data:
            raise ValueError("No data provided to update")

        if not where:
            raise ValueError("WHERE conditions are required")

        set_clause = ", ".join(f"{col}=?" for col in data)
        where_clause = " AND ".join(f"{col}=?" for col in where)

        sql = f"UPDATE {table} SET {set_clause} WHERE {where_clause}"

        values = tuple(data.values()) + tuple(where.values())

        cursor = self.conn.execute(sql, values)
        self.conn.commit()

        return cursor.rowcount

    def count(self, table: str) -> int:
        sql = f"SELECT COUNT(*) FROM {table}"
        return self.conn.execute(sql).fetchone()[0]


    def search_like(self, table: str, column: str, query: str):
        sql = f"""
            SELECT *
            FROM {table}
            WHERE {column} LIKE ?
        """

        return self.conn.execute(
            sql,
            (f"%{query}%",)
        ).fetchall()

 
