#JOSE DAVID LECOÑA HUAYHUA
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']="sqlite:///products.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db = SQLAlchemy(app)

#CREACION DEL MODELO

class Product(db.Model):
    #Nombre de la tabla
    __tablename__="product"
    #definicion de campos
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String,nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"(Name: {self.name}, Price: {self.price}, Stock: {self.stock})"
    
#INICIALIZACION DE LA BASE DE DATOS

def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada Exitosamente")

#OPERACIONE CRUD

#INSERCION
def insertar_productos():
    with app.app_context():

        product1 =Product(name="PlayStation 5", price=7000, stock=50)
        product2 =Product(name="Xbox Series X", price=5200, stock=20)
        product3 =Product(name="Nintendo Switch Oled", price=3500, stock=15)
        product4 =Product(name="Nintendo Switch 2", price=9200, stock=25)
        product5 =Product(name="RTX 3050 6gb", price=4000, stock=5)

        db.session.add(product1)
        db.session.add(product2)
        db.session.add(product3)
        db.session.add(product4)
        db.session.add(product5)

        db.session.commit()
        print("USUARIOS INSERTADOS")

#READ (LISTAR LOS PRODUCTOS)
def query_products():
    with app.app_context():
        productos = Product.query.all()

        print("\nLISTADO DE PRODUCTOS")
        for item in productos:
            print(item)

        #Consultas filtradas
        print("\nPRODUCTOS CON UN PRECIO MAYOR A 5000")
        filtrados = Product.query.filter(Product.price >=5000).all()
        for item in filtrados:
            print(item)

        #Obtener un solo producto
        print("\nPRODUCTO CON ID 2")
        product = Product.query.filter_by(id=2).first()
        if product:
            print(product)
        else:
            print("Producto no encontrado")

#UPDATE (Actualizar productos)
def update_product():
    with app.app_context():
        print("\nACTUALIZACION DE UN REGISTRO id 1")
        producto = Product.query.filter_by(id=1).first()
        if producto:
            producto.name="Play 6"
            producto.price = 2500
            producto.stock=100
            db.session.commit()
            print("\nPRODUCTO ACTUALIZADO",producto)
        else:
            print("PRODUCTO NO ENCONTRADO")

#DELETE (Eliminar un producto)
def delete_product():
    with app.app_context():
        print("\nELIMINACION DE REGISTROS PRODUCTO CON ID=4")
        product = Product.query.filter_by(id=4).first()

        if product:
            db.session.delete(product)
            db.session.commit()
            print("PRODUCTO ELIMINADO CORRECTAMENTE")
        else:
            print("PRODUCTO NO ENCONTRADO")



if __name__=="__main__":
    init_db()
    #insertar_productos()
    #query_products()
    #update_product()
    query_products()
    delete_product()
    query_products()