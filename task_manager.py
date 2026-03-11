class TaskManager:
    def __init__(self, filename="tasks.txt"):
        self.tasks=[]
        self.filename= filename
        self.load_tasks()
    
    #methodlar
    def load_tasks(self):
        try:
            with open(self.filename,"r", encoding="utf-8") as file:
                for row in file:
                    self.tasks.append(row.strip())
               
        except:
            print(f"file:{self.filename} not found")

    def add_task(self, tasks):
        self.tasks.append(tasks)
                

    def list_tasks(self):
        for i, task in enumerate(self.tasks,1):
            print(f"{i}-{task}")
    
    def save_tasks(self):
        with open(self.filename,"w", encoding="utf-8") as file:
            for task in self.tasks:
                file.write(task +  "\n")

    def del_tasks(self,index):
        self.tasks.pop(index-1)