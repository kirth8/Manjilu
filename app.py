from flask import Flask
from routers import routers

app = Flask(__name__)
app.secret_key = "supersecretkey"

routers.init_app(app)

if __name__ == '__main__':
    app.run(host='localhost', port=5000)  # Cambié 'ost' por 'host'




# # Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
# # .\Ponce\Scripts\activate