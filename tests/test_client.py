import httpx
import pytest
import respx

from zypodbank import ZypodClient, crypto
from zypodbank.client import PROD_BASE_URL


def test_crypto_roundtrip():
    enc = crypto.encrypt("api#zypod")
    assert crypto.decrypt(enc) == "api#zypod"


def test_key_length():
    assert len(crypto.derive_key()) == 16


@pytest.mark.asyncio
@respx.mock
async def test_auth_flow_and_headers():
    respx.post(PROD_BASE_URL + "api/Device/Handshake").mock(
        return_value=httpx.Response(200, json={"keyId": "K123"})
    )
    respx.post(PROD_BASE_URL + "api/Account/RequestOtp").mock(
        return_value=httpx.Response(200, json={"success": True})
    )
    respx.post(PROD_BASE_URL + "api/Account/VerifyOtp").mock(
        return_value=httpx.Response(200, json={"accessToken": "AT", "refreshToken": "RT"})
    )
    profile_route = respx.get(PROD_BASE_URL + "api/Account/GetMyProfile").mock(
        return_value=httpx.Response(200, json={"name": "Ali"})
    )

    async with ZypodClient() as z:
        await z.handshake()
        assert z.session.key_id == "K123"
        await z.request_otp("09120000000")
        await z.verify_otp("1234", "09120000000")
        assert z.session.access_token == "AT"
        me = await z.account.get_my_profile()
        assert me["name"] == "Ali"

    req = profile_route.calls.last.request
    assert req.headers["Authorization"] == "Bearer AT"
    assert req.headers["keyId"] == "K123"
    assert req.headers["platform"] == "android"


@pytest.mark.asyncio
@respx.mock
async def test_retry_on_500():
    route = respx.get(PROD_BASE_URL + "api/System/IsServicesFaulty").mock(
        side_effect=[httpx.Response(500), httpx.Response(200, json={"ok": True})]
    )
    async with ZypodClient(max_retries=2) as z:
        out = await z.system.is_services_faulty()
    assert out == {"ok": True}
    assert route.call_count == 2
