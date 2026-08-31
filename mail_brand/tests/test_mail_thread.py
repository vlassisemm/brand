from odoo.addons.mail_brand.tests.common import MailBrandCommon


class TestMailThread(MailBrandCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.test_brand.website = "brand.example"
        cls.message = cls.test_contact.message_post(body="<p>Test branded email</p>")

    def test_branded_notification_rendering_context(self):
        company = self.env.company
        context = self.test_contact.with_context(
            email_brand=self.test_brand.id
        )._notify_by_email_prepare_rendering_context(
            self.message,
            msg_vals={},
            force_record_name="Forced record name",
        )

        self.assertEqual(context["company"], company)
        self.assertEqual(context["brand"], self.test_brand)
        self.assertTrue(context["has_brand"])
        self.assertEqual(context["website_url"], "https://brand.example")
        self.assertEqual(context["record_name"], "Forced record name")

    def test_branded_notification_renders_brand_logo(self):
        record = self.test_contact.with_context(email_brand=self.test_brand.id)
        render_values = record._notify_by_email_prepare_rendering_context(
            self.message,
            msg_vals={},
        )
        rendered = record._notify_by_email_render_layout(
            self.message,
            {
                "button_access": False,
                "has_button_access": False,
            },
            msg_vals={"email_layout_xmlid": "mail.mail_notification_light"},
            render_values=render_values,
        )

        self.assertIn(
            f"/logo.png?company={self.test_brand.id}&amp;bstyle=1",
            str(rendered),
        )

    def test_unbranded_notification_context(self):
        context = self.test_contact._notify_by_email_prepare_rendering_context(
            self.message,
            msg_vals={},
        )

        self.assertEqual(context["company"], self.env.company)
        self.assertFalse(context["brand"])
        self.assertFalse(context["has_brand"])
