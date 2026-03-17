import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Pizza(db.Model):
    __tablename__ = "pizza"
    id_pizza = db.Column(db.Integer, primary_key = True)
    tamano = db.Column(db.String(20))
    ingredientes = db.Column(db.String(200))
    precio = db.Column(db.Numeric(8,2))
    
    detalles = db.relationship(
        'DetallePedido',
        back_populates = 'pizza' 
    )


class Cliente(db.Model):
    __tablename__ = 'cliente'
    id_cliente = db.Column(db.Integer, primary_key = True)
    nombre = db.Column(db.String(100))
    direccion = db.Column(db.String(200))
    telefono = db.Column(db.String(20))
    
    pedidos = db.relationship(
        'Pedido',
        back_populates = 'cliente'
    )
    
    
class Pedido(db.Model):
    __tablename__ = 'pedido'
    id_pedido = db.Column(db.Integer, primary_key = True )
    fecha = db.Column(db.Date, default = datetime.date.today)
    total = db.Column(db.Numeric(10,2), nullable = False)
    
    id_cliente = db.Column(
        db.Integer, 
        db.ForeignKey('cliente.id_cliente'),
        nullable = False)
    
    cliente = db.relationship('Cliente',
        back_populates = 'pedidos'
    )
    
    detalles = db.relationship('DetallePedido',
        back_populates = 'pedido'
    )   
    
    
class DetallePedido(db.Model):
    __tablename__ = 'detalle_pedido'
    id_detalle = db.Column(db.Integer, primary_key = True)
    
    cantidad = db.Column(db.Integer)
    subtotal = db.Column(db.Numeric(10, 2))    
        
    id_pedido = db.Column(
        db.Integer,
        db.ForeignKey('pedido.id_pedido'),
        nullable = False
        )
        
    id_pizza = db.Column(
        db.Integer,
        db.ForeignKey('pizza.id_pizza'),
        nullable = False
        )
    
    pedido = db.relationship(
        'Pedido',
        back_populates = 'detalles'
    )
    
    pizza = db.relationship(
        'Pizza',
        back_populates = 'detalles'
    )
    
class Carrito(db.Model):
    
    __tablename__ = 'carrito'
    
    id_carrito = db.Column(db.Integer, primary_key=True)
    tamano = db.Column(db.String(20))
    ingredientes = db.Column(db.String(200))
    cantidad = db.Column(db.Integer)
    precio_u = db.Column(db.Numeric(8,2))
    subtotal = db.Column(db.Numeric(10,2))