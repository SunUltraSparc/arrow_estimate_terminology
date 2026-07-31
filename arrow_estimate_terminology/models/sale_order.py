from odoo import _, fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    # Relabel the existing workflow states without changing their
    # technical values or the standard confirmation workflow.
    state = fields.Selection(
        selection_add=[
            ("draft", "Estimate"),
            ("sent", "Estimate Sent"),
        ],
    )

    def _notify_get_recipients_groups(
        self,
        message,
        model_description,
        msg_vals=False,
    ):
        """Use Estimate terminology in sale-order email action buttons.

        Odoo creates these titles in Python rather than in the editable
        email template. The logic mirrors Odoo 19's standard method and
        changes only the displayed noun.
        """
        groups = super()._notify_get_recipients_groups(
            message,
            model_description,
            msg_vals=msg_vals,
        )

        if not self or self.env.context.get("proforma"):
            return groups

        self.ensure_one()

        try:
            customer_portal_group = next(
                group
                for group in groups
                if group[0] == "portal_customer"
            )
        except StopIteration:
            return groups

        access_options = customer_portal_group[2].setdefault(
            "button_access",
            {},
        )
        is_transaction_pending = (
            self.get_portal_last_transaction().state == "pending"
        )

        if self._has_to_be_signed():
            if self._has_to_be_paid():
                access_options["title"] = (
                    _("View Estimate")
                    if is_transaction_pending
                    else _("Sign & Pay Estimate")
                )
            else:
                access_options["title"] = _("Accept & Sign Estimate")
        elif self._has_to_be_paid() and not is_transaction_pending:
            access_options["title"] = _("Accept & Pay Estimate")
        elif self.state in ("draft", "sent"):
            access_options["title"] = _("View Estimate")

        return groups
