from flask import Flask, request, jsonify
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
import os

app = Flask(__name__)

# ======================================================
# GOOGLE SHEETS
# ======================================================
SCOPE = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

# 🔒 CAMINHO ABSOLUTO DO JSON (FIX DEFINITIVO)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CRED_JSON = os.path.join(BASE_DIR, "solar-nimbus-477516-b0-98304e61fea2.json")

creds = ServiceAccountCredentials.from_json_keyfile_name(
    CRED_JSON,
    SCOPE
)

client = gspread.authorize(creds)

SPREADSHEET_ID = "1VfKlTgLHhiDIvh-Et2z_w0cSZNoGr6jGFGxDeAyf7JY"
sheet_cad = client.open_by_key(SPREADSHEET_ID).worksheet("CADVEICULO")

# ======================================================
# 🔍 BUSCAR RESERVA (NOME ↔ NÚMERO)
# ======================================================
@app.route("/buscar-reserva", methods=["POST"])
def buscar_reserva():
    data = request.get_json()
    tipo = data.get("tipo")

    rows = sheet_cad.get_all_records()

    for row in rows:
        num = str(row.get("NUMRESERVA", "")).strip()
        nome = str(row.get("NOME", "")).strip()

        if tipo == "numero" and num == str(data.get("numReserva", "")).strip():
            return jsonify({
                "numReserva": num,
                "nomeReserva": nome
            }), 200

        if tipo == "nome" and nome.lower() == str(data.get("nomeReserva", "")).lower().strip():
            return jsonify({
                "numReserva": num,
                "nomeReserva": nome
            }), 200

    return jsonify({"erro": "Reserva não encontrada"}), 404


# ======================================================
# 🚗 CADASTRAR VEÍCULO (SÓ APÓS BUSCA)
# ======================================================
@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    data = request.get_json()
    now = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    if not data.get("numReserva") or not data.get("nomeReserva"):
        return jsonify({"erro": "Faça a busca da reserva antes de cadastrar"}), 400

    sheet_cad.append_row([
        data.get("nomeReserva"),
        data.get("numReserva"),
        data.get("placaVeiculo", "").upper(),
        "ENTRADA",
        now
    ], value_input_option="USER_ENTERED")

    return jsonify({"status": "ok"}), 200


# ======================================================
# ▶ START
# ======================================================
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
