from flask import Flask
import pymysql

app = Flask(__name__)

def db_connection():
    
    try:
        connection = pymysql.connect(
            host='mysql_isra_container',  # Use the container name
            user='root',
            password='demopassword',
            database='demodb'
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None


@app.route('/')
def home():
    return 'Hello, Flask app running in a container!'

@app.route('/insert_data')
def insert_data():
    connection = db_connection()
    if connection:
        try:
            cursor = connection.cursor()
            insert_query = "INSERT INTO customers (city, temperature) VALUES (%s, %s)"
            data = ("New York", 22.5)
            cursor.execute(insert_query, data)
            connection.commit()
            return 'Data inserted successfully!'
        except Exception as e:
            return f"An error occurred: {e}"
        finally:
            cursor.close()
            connection.close()
    else:
        return "Failed to connect to the database."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)