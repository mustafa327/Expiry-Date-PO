from dateutil.relativedelta import relativedelta
from odoo import api, fields, models


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'
    
    # New date field on purchase lines
    expiry_date = fields.Date(
        string="Expiry Date",
        help="Expected expiry date of the goods on this purchase order line."
    )

    @api.onchange('product_id', 'date_planned')
    def _onchange_product_id_set_expiry(self):
        """Propose a default expiry date from the product’s expiration time."""
        for line in self:
            line.expiry_date = False
            if line.product_id and line.date_planned:
                expiration_days = line.product_id.expiration_time  # days configured on product
                if expiration_days:
                    line.expiry_date = fields.Date.to_date(line.date_planned) + relativedelta(days=expiration_days)


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'
    
    # Related field to show expiry date during receipt operations
    purchase_expiry_date = fields.Date(
        string="Expected Expiry Date",
        related='move_id.purchase_line_id.expiry_date',
        readonly=True,
        store=True,
        help="Expected expiry date coming from the related purchase order line."
    )
