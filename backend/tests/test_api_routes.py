from xxlimited_35 import Null

import pytest
from dockanddash.api import app



@pytest.fixture
def client():
    client = app.test_client()
    return client


def test_client_works(client):
    assert client is not None


@pytest.mark.parametrize("endpoint", ["/activecontainers",
                                      "/inactivecontainers",
                                      "/volumes",
                                      "/images",
                                      "/networks"])
def test_routes_all_200(client, endpoint):
    res = client.get(endpoint)
    assert res.status_code == 200


def test_volume_endpoint(client):
    res = client.get("/volumes")
    json_data = res.json
    assert "volumes" in json_data
    assert type(json_data["volumes"]) == list

def test_active_containers(client):
    res = client.get("/activecontainers")
    json_data = res.json
    assert "containers" in json_data
    assert type(json_data["containers"]) == list


def test_inactive_containers(client):
    res = client.get("/inactivecontainers")
    json_data = res.json
    assert "containers" in json_data
    assert type(json_data["containers"]) == list


def test_images(client):
    res = client.get("/images")
    json_data = res.json
    assert "images" in json_data
    assert type(json_data["images"]) == list


def test_networks(client):
    res = client.get("/networks")
    json_data = res.json
    assert "networks" in json_data
    assert type(json_data["networks"]) == list


def test_fake_endpoint(client):
    fake_endpoint = "/thisendpointisnotreal"
    res = client.get(fake_endpoint)
    json_data = res.json
    assert res.status_code == 404
    assert "error" in json_data
    assert json_data["error"] == "Not Found"


