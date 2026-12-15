import database as db
from datetime import date as Date
from datetime import timedelta
import json




class user :

    def __init__(self):
        self.console = db.database("main")
        self.console.create_file("main")
        self.console.connect("main")
        self.console.create_table(
            "users",
            id = (int,"auto"),
            name = str,
            number = str,
            date_1 = str, 
            date_2 = str,
            hist = str,
            )

        
    
        
    def add_user(self,name:str,number:str|None=None,date:tuple|None=None,pay:bool=None):

        date_1 = None
        date_2 = None
        hist = None

        if pay == True :
                start = Date.today()
                date_1 = Date.isoformat(start)
                date_2 = Date.isoformat(start + timedelta(days=30))
                hist = json.dumps({
                        "hist": [[date_1, date_2]]
                        })
                
        elif date is not None:
        
            date_1 , date_2 = date

            if date_1 is not None and date_2 is not None:
                hist = json.dumps({
                    "hist": [[date_1, date_2]]
                })

        self.console.insert(
            "users",
            name = name,
            number = number,
            date_1 = date_1,
            date_2 = date_2,
            hist = hist,
        )

    def search_user(self,id:int,column=None):
        rows = self.console.search("users", id=id)
        
        if not rows:
            return None
        
        user = rows[0]
        
        if column is None:
            return user
        
        columns = {
            "id": 0,
            "name": 1,
            "number": 2,
            "date_1": 3,
            "date_2": 4,
            "hist": 5
        }
        
        if column not in columns:
            raise ValueError(f"Unknown column: {column}")
                
        if columns[column] == 5 and user[columns[column]] is not None :
            hist_json = user[columns[column]]
            hist = json.loads(hist_json)
            return hist
        else :
            return user[columns[column]]
        

    def upd_user(self,id:int,name:str=None,number:str=None,date:tuple=None,log:bool=None):
    
        data = {}
    
        if date is not None and None not in date:
            
            search = self.console.search("users", id = id )
            hist_json = search[0][5]
            if hist_json is not None :
                hist = json.loads(hist_json)
                history = hist["hist"]
                history.append([date[0],date[1]])
                hist_json = json.dumps(hist)
                data["hist"] = hist_json
            else :
                pass
                   
        if name is not None:
            data["name"] = name
    
        if number is not None:
            data["number"] = number
    
        if date is not None:
            if date[0] is not None :
               data["date_1"] = date[0]
            if date[1] is not None :
                data["date_2"] = date[1]
    
        if data :
            self.console.update("users", where={"id": id}, **data)

        

    def del_user(self,id:int):

        self.console.delete(
            "users",
            id = id
        )


    def search_like(self,column:str,query:str):
        search = self.console.search_like("users",column,query)
        return search

    
    def pay(self, id: int, start_from_now: bool = None, add_30_days:bool=None):
            
            today = Date.today()
        
            date_1 = self.search_user(id, "date_1")
            date_2 = self.search_user(id, "date_2")


            if start_from_now == True or date_1 is None or date_2 is None and add_30_days is None:
                date_1_ = today
                date_2_ = today+timedelta(days=30)
                new_date = (
                    date_1_.isoformat(),
                    date_2_.isoformat()
                )
                self.upd_user(id=id,date=new_date)


            if add_30_days == True and date_1 is not None and date_2 is not None and start_from_now is None:
                date_1_ = Date.fromisoformat(date_2)
                date_2_ = date_1_ + timedelta(days=30)
                new_date = (
                        date_1_.isoformat(),
                        date_2_.isoformat()
                    )
                self.upd_user(id=id,date=new_date)
            else :
                return None     
        
    def users_list(self):
        users = self.console.select_all("users")
        return users 

    def users_count(self):
        count  = self.console.count("users")
        return count

    
    def users_list_show(self):
        data = self.console.select_columns(
                    "users",
                    "id",
                    "name",
                    "number",
                    "date_1",
                    "date_2",
                )
        return data

