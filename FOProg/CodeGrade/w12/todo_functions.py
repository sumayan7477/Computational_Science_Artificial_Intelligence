def parse_arguments(args):
    if len(args)==0:
        return ("usage",None)
    
    command = args[0]

    if command == "add":
        if len(args) < 2:
            return("usage", None)
        title = args[1]
        for word in args[2:]:
            title = title + " " + word
        return ("add" , title)
    elif command == "list":
        if len(args)==1:
            return("list", None)
    elif command =="done":
        if len(args) != 2:
            return ("usage", None)
        try:
            number = int(args[1])
            return("done" , number)
        except ValueError:
            return("usage", None)
    return("usage" ,None)

def add_task(tasks , title):
    task = {"title": title, "done":False}
    tasks.append(task)
    return len(tasks)

def mark_done(tasks, number):
    if number < 1 or number>len(tasks):
        return False
    tasks[number -1]["done"] =True
    return True

def format_tasks(tasks):
    if len(tasks)==0:
        return["No tasks."]
    lines =[]

    for i in range(len(tasks)):
        title = tasks[i]["title"]
        done = tasks[i]["done"]

        if done == True:
            status = "[x]"
        else:
            status = "[ ]"

        line = f"{i+1}. {status} {title}"
        lines.append(line)
    return lines


















    
            