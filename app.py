from flask import Flask, jsonify
from flask_cors import CORS
from routes.gantt_routes import calculate
from services.date_plus_tot import date_plus_tot
from services.chemin_critique import chemin_critique
from services.date_plus_tard import tache_successeur
from services.date_plus_tard import date_plus_tard
from services.marge import calcul_marges

app = Flask(__name__)
CORS(app)

app.register_blueprint(calculate, url_prefix='/api')

if __name__ == '__main__':
    test_tasks = {
        "A": {"duration": 3, "antTask": []},
        "B": {"duration": 4, "antTask": ["A", "I"]},
        "C": {"duration": 1, "antTask": ["B"]},
        "D": {"duration": 4, "antTask": []},
        "E": {"duration": 2, "antTask": ["D", "H"]},
        "F": {"duration": 5, "antTask": ["E", "I"]},
        "G": {"duration": 1, "antTask": []},
        "H": {"duration": 3, "antTask": ["G"]},
        "I": {"duration": 5, "antTask": ["H"]},
        "J": {"duration": 2, "antTask": ["L"]},
        "K": {"duration": 3, "antTask": ["I", "J"]},
        "L": {"duration": 4, "antTask": []},
        "M": {"duration": 2, "antTask": ["I"]},
        "N": {"duration": 2, "antTask": ["M", "T"]},
        "O": {"duration": 3, "antTask": ["C", "F", "M"]},
        "P": {"duration": 3, "antTask": ["N", "O"]},
        "Q": {"duration": 2, "antTask": ["P"]},
        "R": {"duration": 1, "antTask": ["K", "N", "O"]},
        "S": {"duration": 3, "antTask": ["R"]},
        "T": {"duration": 10, "antTask": ["L"]},
    }
    
    tot = date_plus_tot(test_tasks)
    path = chemin_critique(test_tasks)
    successeurs = tache_successeur(test_tasks)
    tard = date_plus_tard(test_tasks)
    marges = calcul_marges(test_tasks)
    
    print("Dates au plus tôt :", tot)
    print("Chemin critique :", path)
    print("Successeurs :", successeurs)
    print("Dates au plus tard :", tard)
    marges_totales = {task: data["totale"] for task, data in marges.items()}
    print(marges_totales)

    marges_libres = {task: data["libre"] for task, data in marges.items()}
    print(marges_libres)





