import base64
from io import BytesIO

from PIL import Image

from odoo.addons.mail_brand.tests.common import MailBrandCommon


class TestResBrand(MailBrandCommon):
    def test_compute_logo_web(self):
        partner = self.env["res.partner"].create(
            {"name": "Test Partner", "image_1920": self.icon_base64}
        )
        brand = self.env["res.brand"].create({"partner_id": partner.id})
        self.assertTrue(brand.logo_web, "logo_web should be computed and not empty")

    def test_logo_web_recomputed_after_partner_image_change(self):
        self.test_brand.partner_id.image_1920 = self.icon_base64
        original_logo = self.test_brand.logo_web
        self.assertTrue(original_logo)
        image_stream = BytesIO()
        Image.new("RGB", (64, 32), color="red").save(image_stream, format="PNG")

        self.test_brand.partner_id.image_1920 = base64.b64encode(
            image_stream.getvalue()
        )

        self.assertTrue(self.test_brand.logo_web)
        self.assertNotEqual(self.test_brand.logo_web, original_logo)
