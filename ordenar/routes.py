from . import ordenar
from flask import render_template, request, session, redirect, url_for, flash
from models import db, Pizza, Cliente, Pedido, DetallePedido, Carrito
import forms
from datetime import date

@ordenar.route("/ordenar", methods=['GET', 'POST'])
def ordenarIndex():

    pizza = forms.pizzaForm()    
    cliente = forms.pedidoForm()  
    hoy = date.today()

    if request.method == 'GET':
        if 'cliente_datos' in session:

            cliente.nombre.data = session['cliente_datos'].get('nombre')
            cliente.direccion.data = session['cliente_datos'].get('direccion')
            cliente.telefono.data = session['cliente_datos'].get('telefono')

            fecha_str = session['cliente_datos'].get('fecha')
            if fecha_str:
                cliente.fecha.data = date.fromisoformat(fecha_str)
            else:
                cliente.fecha.data = hoy
        else:
            cliente.fecha.data = hoy

    if request.method == 'POST':

        if 'submit' in request.form:

            p_valida = pizza.validate()
            c_valida = cliente.validate()

            if p_valida and c_valida:

                session['cliente_datos'] = {
                    'nombre': cliente.nombre.data,
                    'direccion': cliente.direccion.data,
                    'telefono': cliente.telefono.data,
                    'fecha': cliente.fecha.data.isoformat()
                }

                precios = {'Chica': 40, 'Mediana': 80, 'Grande': 120}
                subtotal_base = precios.get(pizza.tamano.data, 0)

                ingredientes = []
                extras = 0

                if pizza.peperoni.data:
                    ingredientes.append("Peperoni")
                    extras += 10
                if pizza.pina.data:
                    ingredientes.append("Piña")
                    extras += 10
                if pizza.champinon.data:
                    ingredientes.append("Champiñón")
                    extras += 10

                precio_u = subtotal_base + extras
                subtotal = precio_u * pizza.cantidad.data

                pizza_temp = Carrito(
                    tamano=pizza.tamano.data,
                    ingredientes=", ".join(ingredientes),
                    cantidad=pizza.cantidad.data,
                    precio_u=precio_u,
                    subtotal=subtotal
                )

                db.session.add(pizza_temp)
                db.session.commit()

                flash(f"Pizza {pizza.tamano.data} añadida al carrito")
                return redirect(url_for('.ordenarIndex'))

        if 'confirmar' in request.form:

         if cliente.validate():

            carrito = Carrito.query.all()
            if not carrito:
                flash("Carrito vacío")
                return redirect(url_for('.ordenarIndex'))

            total_p = sum(item.subtotal for item in carrito)

            try:

                cliente_db = Cliente(
                    nombre=cliente.nombre.data,
                    direccion=cliente.direccion.data,
                    telefono=cliente.telefono.data
                )

                db.session.add(cliente_db)
                db.session.flush()

                pedido = Pedido(
                    id_cliente=cliente_db.id_cliente,
                    fecha=cliente.fecha.data,
                    total=total_p
                )

                db.session.add(pedido)
                db.session.flush()

                for item in carrito:
                    pizza_db = Pizza(
                        tamano=item.tamano,
                        ingredientes=item.ingredientes,
                        precio=item.precio_u
                    )

                    db.session.add(pizza_db)
                    db.session.flush()

                    detalle = DetallePedido(
                        id_pedido=pedido.id_pedido,
                        id_pizza=pizza_db.id_pizza,
                        cantidad=item.cantidad,
                        subtotal=item.subtotal
                    )
                    db.session.add(detalle)

                db.session.commit()
                Carrito.query.delete()
                db.session.commit()

                session.pop('cliente_datos', None)

            
                flash(f"Compra terminada. Total a pagar: ${total_p:.2f}")

                return redirect(url_for('.ordenarIndex'))

            except Exception as e:
                db.session.rollback()
                print("ERROR REAL:", e)
                flash(f"Error al procesar pedido: {e}")

    carrito = Carrito.query.all()
    ventas_dia = Pedido.query.filter_by(fecha=hoy).all()
    total_hoy = sum(v.total for v in ventas_dia)

    return render_template("ordenar/ordenar.html", pizza=pizza, cliente=cliente,
        carrito=carrito, ventas_dia=ventas_dia, total_ventas_hoy=total_hoy
    )


@ordenar.route("/quitar/<int:id>")
def quitar(id):

    pizza_item = Carrito.query.filter_by(id_carrito=id).first()

    if pizza_item:
        db.session.delete(pizza_item)
        db.session.commit()
        flash(f"Se quitó la pizza {pizza_item.tamano}")
    else:
        print("No se encontró la pizza")

    return redirect(url_for('.ordenarIndex'))