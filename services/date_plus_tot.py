from collections import deque

def topological_sort(tasks):
    """Trie les tâches dans un ordre topologique."""
    indegree = {task: 0 for task in tasks}  
    
    for task in tasks:
        for ant in tasks[task]["antTask"]:
            indegree[task] += 1
    
    queue = deque([task for task in tasks if indegree[task] == 0])
    sorted_tasks = []
    
    while queue:
        task = queue.popleft()
        sorted_tasks.append(task)
        
        for next_task in tasks:
            if task in tasks[next_task]["antTask"]:
                indegree[next_task] -= 1
                if indegree[next_task] == 0:
                    queue.append(next_task)
    
    return sorted_tasks


def date_plus_tot(tasks):
    sorted_tasks = topological_sort(tasks)
    earliest_start = {task: (0, tasks[task]["duration"]) for task in tasks} 

    for task in sorted_tasks:
        if not tasks[task]["antTask"]:
            start_tot = 0
        else:
            start_tot = max(
                earliest_start[ant][1]
                for ant in tasks[task]["antTask"]
            )

        end_tot = start_tot + tasks[task]["duration"]
        earliest_start[task] = (start_tot, end_tot)

    return earliest_start
