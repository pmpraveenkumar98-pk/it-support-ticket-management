from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

db_config = {
    "host": "mysql-service",
    "user": "root",
    "password": "root123",
    "database": "supportdb"
}

@app.route("/")
def home():
    return "Backend API is Running"

@app.route("/ticket", methods=["POST"])
def create_ticket():

    data = request.get_json()

    employee_name = data.get("employee_name")
    employee_id = data.get("employee_id")
    email = data.get("email")
    phone = data.get("phone")
    department = data.get("department")
    priority = data.get("priority")
    category = data.get("category")
    title = data.get("title")
    description = data.get("description")

    try:
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()

        query = """
        INSERT INTO tickets
        (employee_name, employee_id, email, phone, department,
         priority, category, title, description)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            employee_name,
            employee_id,
            email,
            phone,
            department,
            priority,
            category,
            title,
            description
        )

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()

        return jsonify({
            "message": "Ticket Created Successfully"
        }), 201

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
