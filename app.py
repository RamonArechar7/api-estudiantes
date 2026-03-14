from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuración de la base de datos SQLite
# Se usará un archivo local llamado estudiantes.db
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///estudiantes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar la base de datos
db = SQLAlchemy(app)

# Definición del modelo Estudiante
class Estudiante(db.Model):
    __tablename__ = 'estudiantes'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    carrera = db.Column(db.String(100), nullable=False)
    semestre = db.Column(db.Integer, nullable=False)

    # Método para convertir el objeto a un diccionario (útil para la respuesta JSON)
    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'carrera': self.carrera,
            'semestre': self.semestre
        }

# Endpoint para agregar un estudiante (Crear - POST)
@app.route('/estudiantes', methods=['POST'])
def agregar_estudiante():
    datos = request.get_json()
    
    # Validar que la petición contenga todos los datos requeridos
    if not datos or not all(k in datos for k in ('nombre', 'carrera', 'semestre')):
        return jsonify({'error': 'Faltan datos requeridos: nombre, carrera o semestre'}), 400
    
    # Crear una nueva instancia de Estudiante
    nuevo_estudiante = Estudiante(
        nombre=datos['nombre'],
        carrera=datos['carrera'],
        semestre=datos['semestre']
    )
    
    # Agregar y guardar en la base de datos
    db.session.add(nuevo_estudiante)
    db.session.commit()
    
    # Retornar respuesta exitosa
    return jsonify({
        'mensaje': 'Estudiante registrado exitosamente', 
        'estudiante': nuevo_estudiante.to_dict()
    }), 201

# Endpoint para consultar todos los estudiantes (Leer - GET)
@app.route('/estudiantes', methods=['GET'])
def obtener_estudiantes():
    # Consultar todos los registros de la tabla estudiantes
    estudiantes = Estudiante.query.all()
    
    # Convertir cada objeto Estudiante a diccionario
    resultado = [estudiante.to_dict() for estudiante in estudiantes]
    
    # Retornar la lista en formato JSON
    return jsonify(resultado), 200

# Endpoint para consultar un estudiante por su ID (Leer - GET)
@app.route('/estudiantes/<int:id>', methods=['GET'])
def obtener_estudiante(id):
    estudiante = Estudiante.query.get_or_404(id)
    return jsonify(estudiante.to_dict()), 200

# Endpoint para actualizar un estudiante por ID (Actualizar - PUT)
@app.route('/estudiantes/<int:id>', methods=['PUT'])
def actualizar_estudiante(id):
    estudiante = Estudiante.query.get_or_404(id)
    datos = request.get_json()
    
    if not datos:
        return jsonify({'error': 'No se proporcionaron datos para actualizar'}), 400
    
    # Actualizar campos si están presentes en la petición
    if 'nombre' in datos:
        estudiante.nombre = datos['nombre']
    if 'carrera' in datos:
        estudiante.carrera = datos['carrera']
    if 'semestre' in datos:
        estudiante.semestre = datos['semestre']
    
    db.session.commit()
    
    return jsonify({
        'mensaje': 'Estudiante actualizado exitosamente',
        'estudiante': estudiante.to_dict()
    }), 200

# Endpoint para eliminar un estudiante por ID (Eliminar - DELETE)
@app.route('/estudiantes/<int:id>', methods=['DELETE'])
def eliminar_estudiante(id):
    estudiante = Estudiante.query.get_or_404(id)
    
    db.session.delete(estudiante)
    db.session.commit()
    
    return jsonify({'mensaje': f'Estudiante con ID {id} eliminado exitosamente'}), 200

if __name__ == '__main__':
    # Crear la base de datos y sus tablas automáticamente antes de iniciar la app
    with app.app_context():
        db.create_all()
    
    # Iniciar la aplicación
    app.run(debug=True)
