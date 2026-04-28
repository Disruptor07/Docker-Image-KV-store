from flask import Flask, request, jsonify
import threading

app = Flask(__name__)

store = {}
store_lock = threading.Lock()

@app.route('/set',methods=['POST'])
def set_key():
    data = request.get_json()
    key = data.get('key')
    value = data.get('value')
    if not key:
        return jsonify({"error":"key is required"}),400
    with store_lock:
        store[key] = value
    return jsonify({"status":"ok","key":key,"value":value})

@app.route('/get',methods=['GET'])
def get_key():
    key = request.args.get('key')
    if not key:
        return jsonify({"error":"key is required"}),400
    with store_lock:
        value = store.get(key)
    if value is None:
        return jsonify({"error":"key not found"}),404
    return jsonify({"key":key,"value":value})

@app.route('/delete',methods=['DELETE'])
def delete_key():
    key = request.args.get('key')
    if not key:
        return jsonify({"error":"key is required"}),400
    with store_lock:
        if key in store:
            del store[key]
            return jsonify({"status":"ok","key":key})
        else:
            return jsonify({"error":"key not found"}),404
        
@app.route('/getall',methods=['GET'])
def get_all():
    with store_lock:
        result = dict(store)
    return jsonify(result)
if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0',port=5000)