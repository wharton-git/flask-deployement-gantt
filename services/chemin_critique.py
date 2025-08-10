from services.date_plus_tot import date_plus_tot

def chemin_critique(tasks):
    date_tot = date_plus_tot(tasks)

    # dernière tâche du chemin critique
    latest_end = max(date_tot[task][1] for task in tasks)
    end_tasks = [task for task in tasks if date_tot[task][1] == latest_end]

    all_paths = []

    def backtrack(path):
        current_task = path[0]
        earliest_start = date_tot[current_task][0]
        
        # Trouver toutes les tâches pouvant précéder `current_task`
        previous_tasks = [t for t in tasks if date_tot[t][1] == earliest_start]

        # Filtrer les antécédents directs
        valid_previous_tasks = [t for t in previous_tasks if t in tasks[current_task]["antTask"]]

        if not valid_previous_tasks:
            all_paths.append(path)
            return

        for prev_task in valid_previous_tasks:
            backtrack([prev_task] + path)  

    for end_task in end_tasks:
        backtrack([end_task])

    return all_paths


     

