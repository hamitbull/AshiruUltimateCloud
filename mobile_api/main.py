from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/api/status')
def status():
    return jsonify({'status': 'Ashiru Cloud Online'})

if __name__ == '__main__':
    app.run(port=6000)
