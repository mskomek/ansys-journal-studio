"""Check native selector localization and catalog scope handling."""

import pytest

wx = pytest.importorskip("wx")

from ansys_journal_studio.gui import i18n  # noqa: E402
from ansys_journal_studio.gui.browser_views import PRODUCTS  # noqa: E402
from ansys_journal_studio.gui.frame import AnsysFrame  # noqa: E402


@pytest.mark.parametrize("language", ["en", "tr"])
def test_product_selectors_keep_their_scope(wx_session, language, tmp_path):
    config = wx.FileConfig(localFilename=str(tmp_path / "profile.ini"))
    frame = AnsysFrame(config=config)
    try:
        frame.set_language(language)
        assert frame.command_pane.insert_button.GetLabel() == i18n.text("button.insert")
        assert frame.command_pane.edit_button.GetLabel() == i18n.text("tree.insert_edit")
        for label, product in PRODUCTS.items():
            assert frame.product_choice.SetStringSelection(label)
            frame._refresh_browser_context()
            assert frame.command_pane._context == (product, "25.2")
    finally:
        frame.set_language("en")
        frame.Close()
        wx_session.Yield()
