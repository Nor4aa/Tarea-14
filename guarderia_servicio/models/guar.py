from odoo import models, fields


class GuarderiaServicio(models.Model):
    _name = 'guarderia.servicio'
    _description = 'Servicio Guarderia'

    _inherits = {
        'hr.employee': 'employee_id',
        'event.event': 'event_id'
    }

    employee_id = fields.Many2one(
        'hr.employee',
        required=True,
        ondelete='cascade'
    )

    event_id = fields.Many2one(
        'event.event',
        required=True,
        ondelete='cascade'
    )

    descripcion = fields.Text(string="Descripcion")

    rango_edad = fields.Selection([
        ('0_2', '0-2 años'),
        ('3_5', '3-5 años'),
        ('6_8', '6-8 años'),
        ('9_11', '9-11 años')
    ], string="Rango Edad")
