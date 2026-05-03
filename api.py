from flask import Flask, jsonify, request

app = Flask(__name__)

# Base de datos en memoria
usuarios = [
    {"id": 1, "nombre": "Ana", "edad": 20},
    {"id": 2, "nombre": "Luis", "edad": 25},
    {"id": 3, "nombre": "Marisol", "edad": 18}
]

# 🟢 Ruta principal
@app.route("/")
def inicio():
    return jsonify({
        "mensaje": "API PRO funcionando 🚀",
        "endpoints": ["/usuarios", "/usuarios/<id>"]
    })

# 🔍 Obtener usuarios (con filtros)
@app.route("/usuarios", methods=["GET"])
def obtener_usuarios():
    nombre = request.args.get("nombre")
    ordenar = request.args.get("ordenar")

    resultado = usuarios

    # filtro por nombre
    if nombre:
        resultado = [u for u in resultado if nombre.lower() in u["nombre"].lower()]

    # ordenar por edad
    if ordenar == "edad":
        resultado = sorted(resultado, key=lambda x: x["edad"])

    return jsonify(resultado)

# 🔍 Obtener por ID
@app.route("/usuarios/<int:id>", methods=["GET"])
def obtener_usuario(id):
    usuario = next((u for u in usuarios if u["id"] == id), None)
    if usuario:
        return jsonify(usuario)
    return jsonify({"error": "Usuario no encontrado"}), 404

# ➕ Crear usuario (con validación)
@app.route("/usuarios", methods=["POST"])
def crear_usuario():
    data = request.json

    if not data or "id" not in data or "nombre" not in data or "edad" not in data:
        return jsonify({"error": "Datos incompletos"}), 400

    usuarios.append(data)
    return jsonify({"mensaje": "Usuario creado", "usuario": data}), 201

# ✏️ Actualizar usuario
@app.route("/usuarios/<int:id>", methods=["PUT"])
def actualizar_usuario(id):
    data = request.json
    usuario = next((u for u in usuarios if u["id"] == id), None)

    if not usuario:
        return jsonify({"error": "Usuario no encontrado"}), 404

    usuario["nombre"] = data.get("nombre", usuario["nombre"])
    usuario["edad"] = data.get("edad", usuario["edad"])

    return jsonify({"mensaje": "Actualizado", "usuario": usuario})

# ❌ Eliminar usuario
@app.route("/usuarios/<int:id>", methods=["DELETE"])
def eliminar_usuario(id):
    global usuarios
    usuario = next((u for u in usuarios if u["id"] == id), None)

    if not usuario:
        return jsonify({"error": "Usuario no encontrado"}), 404

    usuarios = [u for u in usuarios if u["id"] != id]
    return jsonify({"mensaje": "Eliminado correctamente"})

if __name__ == "__main__":
    app.run(debug=True)