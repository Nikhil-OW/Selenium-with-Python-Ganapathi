import pytest

@pytest.mark.usefixtures("driver","logger")
class BaseTest:
    pass
