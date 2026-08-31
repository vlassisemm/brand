# Copyright (C) 2022 Snakebyte
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class MailThread(models.AbstractModel):
    _inherit = "mail.thread"

    def _notify_by_email_prepare_rendering_context(
        self,
        message,
        msg_vals=False,
        model_description=False,
        force_email_company=False,
        force_email_lang=False,
        force_record_name=False,
    ):
        result = super()._notify_by_email_prepare_rendering_context(
            message,
            msg_vals=msg_vals,
            model_description=model_description,
            force_email_company=force_email_company,
            force_email_lang=force_email_lang,
            force_record_name=force_record_name,
        )

        brand = self.env["res.brand"]
        if self.env.context.get("email_brand"):
            brand = (
                self.env["res.brand"].browse(self.env.context["email_brand"]).exists()
            )
        elif self and "brand_id" in self._fields:
            brand = self[:1].brand_id

        result.update(
            {
                "brand": brand,
                "has_brand": bool(brand),
            }
        )
        if brand:
            result["website_url"] = self._format_website_url(brand.website)
        return result

    def _format_website_url(self, website):
        if website:
            return (
                f"https://{website}"
                if not website.lower().startswith(("http:", "https:"))
                else website
            )
        return False
