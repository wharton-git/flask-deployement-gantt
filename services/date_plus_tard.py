from services.date_plus_tot import date_plus_tot

def tache_successeur(tasks):
    succTask = {task: [] for task in tasks}

    for task in tasks:
        for ant in tasks[task]["antTask"]:
            succTask[ant].append(task)

    return succTask

def date_plus_tard(tasks):
    latest_end = {}
    
    date_tot = date_plus_tot(tasks)
    earliest_end = max(date_tot[task][1] for task in tasks)

    succTask = tache_successeur(tasks)

    for task in tasks:
        if not succTask[task]:
            latest_end[task] = (earliest_end - tasks[task]["duration"], earliest_end)


    for task in sorted(tasks.keys(), key=lambda t: date_tot[t][1], reverse=True):
        if task not in latest_end:
            end_tard = min(latest_end[succ][0] for succ in succTask[task])  # Min des starts des successeurs
            start_tard = end_tard - tasks[task]["duration"]
            latest_end[task] = (start_tard, end_tard)

    return latest_end




