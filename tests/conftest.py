import pytest


@pytest.fixture(scope="session")
def wx_session():
    wx = pytest.importorskip("wx")
    app = wx.GetApp() or wx.App(False)
    app.SetExitOnFrameDelete(False)
    yield app
