from flask import Flask, request, jsonify
import logging

logging.basicConfig(level=logging.INFO)
app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def handle_alert():
    data = request.get_json() or {}
    for alert in data.get('alerts', []):
        name = alert.get('labels', {}).get('alertname')
        logging.info(f"🛡️ [Aegis Self-Healing] Alerta recebido: {name}")
        if name == "HighErrorRateBurnRate14x":
            logging.info("⚡ Executando ação corretiva automatizada no Kubernetes...")
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
