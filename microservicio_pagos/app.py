from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/api/v2/comprar", methods=["POST"], strict_slashes=False)
def realizar_compra():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "El cuerpo debe ser un objeto JSON"}), 400

    producto_id = data.get("producto_id")
    cantidad = data.get("cantidad", 1)
    if not producto_id:
        return jsonify({"error": "Falta el ID del producto"}), 400
    if isinstance(producto_id, bool) or not isinstance(producto_id, int) or producto_id < 1:
        return jsonify({"error": "El ID del producto debe ser un entero positivo"}), 400
    if isinstance(cantidad, bool) or not isinstance(cantidad, int) or cantidad < 1:
        return jsonify({"error": "La cantidad debe ser un entero positivo"}), 400

    # Simulacion de compra requerida por el tutorial: no efectua pagos reales.
    return jsonify({
        "mensaje": "Compra procesada exitosamente por el Microservicio Flask (v2)",
        "producto_id": producto_id,
        "cantidad": cantidad,
        "status": "Aprobado",
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
