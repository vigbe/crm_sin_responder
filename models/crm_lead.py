from odoo import api, fields, models


class CrmLead(models.Model):
    _inherit = 'crm.lead'

    has_unanswered_message = fields.Boolean(
        string='Unanswered Customer Message',
        compute='_compute_has_unanswered_message',
        store=True,
        help=(
            'True if the last message in the chatter (excluding internal '
            'notes) was written by an external contact, not an internal user.'
        ),
    )

    @api.depends('message_ids')
    def _compute_has_unanswered_message(self):
        """Detects if the last non-internal-note message was sent by an
        external contact (portal user or plain contact without internal user).

        Logic:
        - Filter messages to only 'email' and 'comment' types (real human
          messages, not system notifications).
        - Exclude internal notes (subtype = mail.mt_note) because they are
          NOT visible to the customer, so writing one does NOT count as
          answering.
        - Check if the author of the last qualifying message is an internal
          user (res.users with share=False). If NOT → unanswered.
        """
        note_subtype = self.env.ref('mail.mt_note', raise_if_not_found=False)
        note_id = note_subtype.id if note_subtype else 0

        for lead in self:
            # Search for the last non-note, non-system message
            last_msg = self.env['mail.message'].search([
                ('res_id', '=', lead.id),
                ('model', '=', 'crm.lead'),
                ('message_type', 'in', ('email', 'comment')),
                ('subtype_id', '!=', note_id),
                ('author_id', '!=', False),
            ], order='date desc, id desc', limit=1)

            if last_msg:
                # An internal user has share=False on their res.users record
                is_internal = bool(
                    last_msg.author_id.user_ids.filtered(
                        lambda u: not u.share
                    )
                )
                lead.has_unanswered_message = not is_internal
            else:
                lead.has_unanswered_message = False
