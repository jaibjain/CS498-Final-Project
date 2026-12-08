import json
from flask import Flask, jsonify, request, send_from_directory
import backend

app = Flask(__name__, static_folder="static")

def to_json(results):
    return app.response_class(json.dumps(results, default=str), mimetype="application/json")

#display frontend
@app.get("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

#status to check if properly connected to mongodb
@app.get("/status")
def status():
    try:
        return jsonify(mode="live", **backend.status())
    except Exception as e:
        return jsonify(mode="error", db=backend.MONGO_DB, error=str(e))

#run each query
@app.get("/query1")
def query1():
    try:
        #default to blcklcfr if no input
        return to_json(backend.query1(request.args.get("screen_name", "blcklcfr")))
    except Exception as e:
        return jsonify(error=str(e)), 500

@app.get("/query2")
def query2():
    try:
        #$limit 
        return to_json(backend.query2(request.args.get("limit", 1, type=int)))
    except Exception as e:
        return jsonify(error=str(e)), 500

@app.get("/query3")
def query3():
    try:
        return to_json(backend.query3(request.args.get("limit", 1, type=int)))
    except Exception as e:
        return jsonify(error=str(e)), 500

@app.get("/query4")
def query4():
    try:
        return to_json(backend.query4(request.args.get("limit", 100, type=int)))
    except Exception as e:
        return jsonify(error=str(e)), 500

@app.get("/query5")
def query5():
    try:
        #no input needed for 5 and 6
        return to_json(backend.query5())
    except Exception as e:
        return jsonify(error=str(e)), 500

@app.get("/query6")
def query6():
    try:
        return to_json(backend.query6())
    except Exception as e:
        return jsonify(error=str(e)), 500

if __name__ == "__main__":
    app.run(port=5050, debug=True)