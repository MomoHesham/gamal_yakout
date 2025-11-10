from odoo import http
from odoo.http import request
from odoo import _, api, models
import datetime
from datetime import datetime, timedelta
import json
import logging




class GamalYaqoutWebsite(http.Controller):
   @http.route('/', type='http', auth='public', methods=['GET'], csrf=False, website=True)
   def home(self, **kw):
        return http.request.render('gamal_yaqout.home', {})

   @http.route('/country', type='http', auth='public', methods=['GET'], csrf=False, website=True)
   def country(self, **kw):
       return http.request.render('gamal_yaqout.country', {})

   @http.route('/honors', type='http', auth='public', methods=['GET'], csrf=False, website=True)
   def honors(self, **kw):
       return http.request.render('gamal_yaqout.honors', {})

   @http.route('/creation_group', type='http', auth='public', methods=['GET'], csrf=False, website=True)
   def creation_group(self, **kw):
       return http.request.render('gamal_yaqout.creation_group', {})

   @http.route('/theatrical_single', type='http', auth='public', methods=['GET'], csrf=False, website=True)
   def theatrical(self, **kw):
       return http.request.render('gamal_yaqout.theatrical_single', {})

   @http.route('/biography', type='http', auth='public', methods=['GET'], csrf=False, website=True)
   def biography(self, **kw):
       return http.request.render('gamal_yaqout.biography', {})

   @http.route('/Awards', type='http', auth='public', methods=['GET'], csrf=False, website=True)
   def Awards(self, **kw):
       return http.request.render('gamal_yaqout.Awards', {})

   @http.route('/Conferences', type='http', auth='public', methods=['GET'], csrf=False, website=True)
   def conferences(self, **kw):
       return http.request.render('gamal_yaqout.Conferences', {})

   @http.route('/business', type='http', auth='public', methods=['GET'], csrf=False, website=True)
   def business(self, **kw):
       return http.request.render('gamal_yaqout.business', {})

   @http.route('/Books', type='http', auth='public', methods=['GET'], csrf=False, website=True)
   def books(self, **kw):
       return http.request.render('gamal_yaqout.Books', {})

   @http.route('/Researches', type='http', auth='public', methods=['GET'], csrf=False, website=True)
   def researches(self, **kw):
       return http.request.render('gamal_yaqout.Researches', {})

