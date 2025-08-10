from services.date_plus_tot import date_plus_tot
from services.date_plus_tard import tache_successeur
from services.date_plus_tard import date_plus_tard


def calcul_marges(tasks):
    marges = {}

    date_tot = date_plus_tot(tasks)
    date_tard = date_plus_tard(tasks)
    succTask = tache_successeur(tasks)

    for task in tasks:
        marge_totale = date_tard[task][0] - date_tot[task][0]

        if succTask[task]:
            marge_libre = ( min(date_tot[succ][0] for succ in succTask[task]) - tasks[task]["duration"] ) - date_tot[task][0]
        else:
            project_end = max(date_tot[task][1] for task in tasks)

            marge_libre = ( project_end - tasks[task]["duration"] ) - date_tot[task][0]
    
        marges[task] = {"totale": marge_totale, "libre": marge_libre}

    return marges