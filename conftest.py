import requests
import pytest


@pytest.fixture
def client():
    session=requests.Session()
    session.base_url='https://'
    def _get_data(name:str,website:str):
        url=f"{session.base_url}api.{website}.io/?name={name}"
        return session.get(url).json()
    return _get_data


@pytest.fixture
def api_response(request,client):
    name,website,model_class=request.param
    return model_class(**client(name=name,website=website))






