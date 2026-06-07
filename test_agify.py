import pytest
from models import Michael,GenderResponse,NationalityResponse


@pytest.mark.parametrize(
    "api_response",
    [("michael","agify",Michael)],
    indirect=True
)
def test_validate_age(api_response):
    assert api_response.name=="michael"
    assert api_response.age>0


@pytest.mark.parametrize(
    "api_response",
    [("michael","genderize",GenderResponse)],
    indirect=True
)
def test_validate_gender(api_response):
    assert api_response.name=="michael"
    assert isinstance(api_response.gender,str)


@pytest.mark.parametrize(
    "api_response",
    [("michael","nationalize",NationalityResponse)],
    indirect=True
)
def test_validate_nationality(api_response):
    assert api_response.name=="michael"
    assert isinstance(api_response.country,list)