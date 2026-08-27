import pytest,requests
@pytest.mark.api
def test_rest_endpoint(config):
    try: r=requests.get(config['api']['base_url'],timeout=5)
    except requests.RequestException as e: pytest.skip(f'API unavailable: {e}')
    assert r.status_code==200
