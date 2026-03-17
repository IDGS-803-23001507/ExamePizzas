from wtforms import IntegerField, BooleanField, DateField, StringField, SelectField, RadioField
from flask_wtf import FlaskForm
from wtforms import validators

class pizzaForm(FlaskForm):
    
    tamano = RadioField('tamano_pizza', choices=[
        ('Chica', 'Chica $40'),
        ('Mediana', 'Mediana $80'),
        ('Grande', 'Grande $120')
    ], 
    
    validators=[
    validators.DataRequired(message='Debe seleccionar un tamaño para la pizza')
    ])
    
    peperoni = BooleanField('peperoni $10')
    champinon = BooleanField('champiñon $10')
    pina = BooleanField('pina $10')
    
    cantidad = IntegerField('',[
    validators.data_required(message='Dato requerido'),   
    validators.NumberRange(min=1 ,max=10, message='Dato requerido')
    ])
    
    
class pedidoForm(FlaskForm):
    
    nombre = StringField("Nombre", [
        validators.DataRequired(message="El campo es requerido"),
        validators.Length(min=4, max=100, message="Ingresa un nombre válido")
    ])
    
    direccion = StringField("Dirección", [
        validators.DataRequired(message="El campo es requerido"),
        validators.Length(min=5, max=200, message="Dirección no válida")
    ])
    
    telefono = StringField("Teléfono", [
        validators.DataRequired(message="El campo es requerido"),
        validators.Length(min=5, max=20, message="Teléfono no válido")
    ])
    
    fecha = DateField('Fecha de compra', 
            format='%Y-%m-%d', 
            validators=[
                validators.DataRequired(message='La fecha es obligatoria')
                ])

    
class ConsultaDiaForm(FlaskForm):

    dia = SelectField(
        'Día',
        choices=[
            ('lunes','Lunes'),
            ('martes','Martes'),
            ('miercoles','Miércoles'),
            ('jueves','Jueves'),
            ('viernes','Viernes'),
            ('sabado','Sábado'),
            ('domingo','Domingo')
        ],
        
        validators=[
            validators.DataRequired(message='Datos requeridos')
            ])
   
    
class ConsultaMesForm(FlaskForm):

    mes = SelectField(
        'Mes',
        choices=[
            ('enero','Enero'),
            ('febrero','Febrero'),
            ('marzo','Marzo'),
            ('abril','Abril'),
            ('mayo','Mayo'),
            ('junio','Junio'),
            ('julio','Julio'),
            ('agosto','Agosto'),
            ('septiembre','Septiembre'),
            ('octubre','Octubre'),
            ('noviembre','Noviembre'),
            ('diciembre','Diciembre')
        ],
        validators=[
            validators.DataRequired(message='Mes requerido')
            ])


class DetalleForm(FlaskForm):

    id_pedido = IntegerField(
        'ID Pedido',
        validators=[
            validators.DataRequired(message="Dato requerido")
            ])