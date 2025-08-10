from flask import Blueprint, request, jsonify, json
from services.date_plus_tot import date_plus_tot
from services.chemin_critique import chemin_critique
from services.date_plus_tard import tache_successeur, date_plus_tard
from services.marge import calcul_marges


calculate = Blueprint("calculate", __name__)

@calculate.route("/calculate", methods=["POST"])
def calculate_gantt():
    try:
        data = request.get_json()

        print("Received data:", data)
        if not isinstance(data, dict) or "tasks" not in data or not isinstance(data["tasks"], list):
            return jsonify({"error": "Invalid data format"}), 400
        else:
            tasks = {task["name"]: {"duration": int(task["duration"]), "antTask": task["predecessors"]} for task in data["tasks"]}

            dates_tot = date_plus_tot(tasks)
            dates_tard = date_plus_tard(tasks)
            marges = calcul_marges(tasks)
            successeurs = tache_successeur(tasks)

            paths = chemin_critique(tasks)
            return jsonify({
                "dates_tot": dates_tot,
                "dates_tard": dates_tard,
                "marges_totales": {t: str(v["totale"]) for t, v in marges.items()},
                "marges_libres": {t: str(v["libre"]) for t, v in marges.items()},
                "successeurs": successeurs,
                "chemin_critique": paths if isinstance(paths, list) and all(isinstance(p, list) for p in paths) else [paths]  # 🔥 Correction ici
            })

    except json.JSONDecodeError:
        return jsonify({"error": "Invalid JSON format"}), 400