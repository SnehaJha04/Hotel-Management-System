from flask import Flask, render_template, request, jsonify
import subprocess
import json
import os

app = Flask(__name__)

# ===== HOME PAGE =====
@app.route('/')
def home():
    return render_template("index.html")


# ===== ADD DATA (CALL C++) =====
@app.route('/add', methods=['POST'])
def add_data():
    try:
        data = request.json

        # Run C++ program with arguments
        result = subprocess.run([
            "hotel.exe",
            data["Name"],
            data["State"],
            data["Email"],
            data["Mobile"],
            data["Persons"],
            data["Room Type"],
            data["Room No"]
        ], capture_output=True, text=True)

        output = result.stdout.strip()

        if "Success" in output:
            return jsonify({"message": "Data saved successfully!"})
        else:
            return jsonify({"error": output})

    except Exception as e:
        return jsonify({"error": str(e)})


# ===== LOAD DATA =====
@app.route('/data', methods=['GET'])
def get_data():
    try:
        data = []

        # Create file if not exists
        if not os.path.exists("hotel.json"):
            open("hotel.json", "w").close()

        with open("hotel.json", "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        data.append(json.loads(line))
                    except:
                        continue  # skip bad lines

        return jsonify(data)

    except Exception as e:
        return jsonify({"error": str(e)})


# ===== DELETE DATA =====
@app.route('/delete/<room_no>', methods=['DELETE'])
def delete_data(room_no):
    try:
        if not os.path.exists("hotel.json"):
            return jsonify({"error": "No data found!"})

        new_data = []

        with open("hotel.json", "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    record = json.loads(line)
                    if str(record.get("Room No")) != str(room_no):
                        new_data.append(record)

        # Rewrite file
        with open("hotel.json", "w") as f:
            for record in new_data:
                f.write(json.dumps(record) + "\n")

        return jsonify({"message": "Record deleted successfully!"})

    except Exception as e:
        return jsonify({"error": str(e)})


# ===== MAIN =====
if __name__ == "__main__":
    app.run(debug=True)