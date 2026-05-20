from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Anime(models.Model):
    _name = "gestion.anime"
    _description = "Anime"

    name = fields.Char(string="Titulo", required=True)
    genero = fields.Selection([
        ("accion", "Accion"),
        ("comedia", "Comedia"),
        ("drama", "Drama"),
        ("fantasia", "Fantasia"),
        ("romance", "Romance"),
    ], string="Genero")
    estado = fields.Selection([
        ("pendiente", "Pendiente"),
        ("viendo", "Viendo"),
        ("completado", "Completado"),
        ("abandonado", "Abandonado"),
    ], string="Estado", default="pendiente")
    puntuacion = fields.Integer(string="Puntuacion")
    episodios = fields.Integer(string="Episodios totales")
    episodios_vistos = fields.Integer(string="Episodios vistos")
    notas = fields.Text(string="Notas")
    fecha_inicio = fields.Date(string="Fecha inicio")
    fecha_fin = fields.Date(string="Fecha fin")
    saga = fields.Char(string="Saga")
    fecha_emision = fields.Date(string="Fecha emision")
    prioridad = fields.Selection([("baja","Baja"),("media","Media"),("alta","Alta")], string="Prioridad", default="media")
    progreso = fields.Float(string="Progreso", compute="_compute_progreso", store=False)

    @api.depends("episodios", "episodios_vistos")
    def _compute_progreso(self):
        for rec in self:
            if rec.episodios and rec.episodios > 0:
                rec.progreso = (rec.episodios_vistos / rec.episodios) * 100
            else:
                rec.progreso = 0.0

    @api.onchange("episodios_vistos")
    def _onchange_episodios_vistos(self):
        if self.episodios and self.episodios_vistos >= self.episodios and self.episodios > 0:
            self.estado = "completado"
            self.fecha_fin = fields.Date.today()

    @api.onchange("estado")
    def _onchange_estado(self):
        if self.estado == "completado" and not self.fecha_fin:
            self.fecha_fin = fields.Date.today()

    @api.constrains("puntuacion")
    def _check_puntuacion(self):
        for rec in self:
            if rec.puntuacion and not (1 <= rec.puntuacion <= 10):
                raise ValidationError("La puntuacion debe estar entre 1 y 10.")

    @api.constrains("name")
    def _check_nombre(self):
        for rec in self:
            if len(rec.name.strip()) < 2:
                raise ValidationError("El titulo debe tener al menos 2 caracteres.")

    @api.constrains("estado", "episodios", "episodios_vistos")
    def _check_completado(self):
        for rec in self:
            if rec.estado == "completado" and rec.episodios and rec.episodios > 0 and rec.episodios_vistos < rec.episodios:
                raise ValidationError(f"No puedes marcar {rec.name} como Completado con episodios pendientes ({rec.episodios_vistos}/{rec.episodios}).")