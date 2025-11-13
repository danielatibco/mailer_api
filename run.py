from app import create_app, db
from waitress import serve

app = create_app()

with app.app_context():
    db.create_all()


mode='production'

if __name__ == '__main__':
    if mode == 'development':
        app.run(debug=True, port='50001')
    else:
        serve(app, host='0.0.0.0', port=5000, threads=10)







