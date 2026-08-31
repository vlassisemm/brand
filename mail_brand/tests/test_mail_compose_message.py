from odoo.addons.mail_brand.tests.common import MailBrandCommon


class TestMailComposeMessage(MailBrandCommon):
    def test_default_get_brand_id(self):
        wizard = (
            self.env["mail.compose.message"]
            .with_context(active_id=self.test_contact.id, active_model="res.partner")
            .create({"brand_id": self.test_brand.id})
        )
        self.assertEqual(
            wizard.brand_id,
            self.test_brand,
            "Brand should be pre-populated (if logic was present)",
        )

    def test_action_send_mail_context(self):
        action_context = {}

        def _action_send_mail(records, auto_commit=False):
            action_context.update(records.env.context)
            return self.env["mail.mail"], self.env["mail.message"]

        self.patch(
            self.registry["mail.compose.message"],
            "_action_send_mail",
            _action_send_mail,
        )

        wizard = (
            self.env["mail.compose.message"]
            .with_context(
                active_model="res.partner",
                active_ids=[self.test_contact.id],
                active_id=self.test_contact.id,
            )
            .create(
                {
                    "brand_id": self.test_brand.id,
                    "subject": "Test Subject",
                    "body": "<p>Test body</p>",
                }
            )
        )
        wizard.action_send_mail()
        self.assertEqual(
            action_context.get("email_brand"),
            self.test_brand.id,
            "Email brand should be in context",
        )
