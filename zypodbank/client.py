from __future__ import annotations
import asyncio
import platform
from dataclasses import dataclass, field
from typing import Any, Optional
import httpx
from .endpoints import NAMESPACES
from .exceptions import ZypodAPIError, ZypodAuthError, ZypodError, ZypodRateLimitError
PROD_BASE_URL = 'https://mobileapi.bakidz.ir/'
SANDBOX_BASE_URL = 'https://sandbox-mobileapi.bakidz.ir/'
__version__ = '0.1.0'

@dataclass
class DeviceInfo:
    device_name: str = 'ZypodBank-Python'
    client_app_name: str = 'ir.zypod.app'
    client_app_version: str = '5.24.0'
    device_os: str = 'Android'
    device_os_version: str = '13'

    def as_handshake_body(self) -> dict:
        return {'deviceName': self.device_name, 'clientAppName': self.client_app_name, 'clientAppVersion': self.client_app_version, 'deviceOs': self.device_os, 'deviceOsVersion': self.device_os_version}

@dataclass
class Session:
    key_id: Optional[str] = None
    access_token: Optional[str] = None
    refresh_token: Optional[str] = None
    device_id: Optional[str] = None
    extra: dict = field(default_factory=dict)

class ZypodClient:

    def __init__(self, *, base_url: str=PROD_BASE_URL, sandbox: bool=False, device: Optional[DeviceInfo]=None, session: Optional[Session]=None, language: str='fa', timeout: float=30.0, max_retries: int=2, http2: bool=True, max_connections: int=100, headers: Optional[dict]=None, verify: bool=True) -> None:
        self.base_url = SANDBOX_BASE_URL if sandbox else base_url
        self._device = device or DeviceInfo()
        self.session = session or Session()
        self.language = language
        self.max_retries = max_retries
        self._extra_headers = headers or {}
        limits = httpx.Limits(max_connections=max_connections, max_keepalive_connections=max_connections)
        self._http = httpx.AsyncClient(base_url=self.base_url, http2=http2, timeout=timeout, limits=limits, verify=verify)
        for attr, cls in NAMESPACES.items():
            setattr(self, attr, cls(self))

    @property
    def device_info(self) -> DeviceInfo:
        return self._device

    async def __aenter__(self) -> 'ZypodClient':
        return self

    async def __aexit__(self, *exc) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        await self._http.aclose()

    def _build_headers(self, extra: Optional[dict]=None) -> dict:
        h = {'Accept': 'application/json', 'Content-Type': 'application/json', 'Accept-Language': self.language, 'lang': self.language, 'platform': 'android', 'version': self._device.client_app_version, 'app-version': self._device.client_app_version, 'User-Agent': f'ZypodBank-Python/{__version__}'}
        if self.session.key_id:
            h['keyId'] = self.session.key_id
        if self.session.device_id:
            h['deviceId'] = self.session.device_id
        if self.session.access_token:
            h['Authorization'] = f'Bearer {self.session.access_token}'
        h.update(self._extra_headers)
        if extra:
            h.update(extra)
        return h

    async def _request(self, method: str, path: str, *, json: Any=None, params: Optional[dict]=None, headers: Optional[dict]=None, encrypt: bool=False, raw: bool=False, **kw) -> Any:
        if encrypt and json is not None:
            from . import crypto
            import json as _json
            json = {'data': crypto.encrypt(_json.dumps(json, ensure_ascii=False))}
        url = path if path.startswith('http') else path.lstrip('/')
        last_exc: Optional[Exception] = None
        for attempt in range(self.max_retries + 1):
            try:
                resp = await self._http.request(method, url, json=json, params=params, headers=self._build_headers(headers), **kw)
            except httpx.TransportError as e:
                last_exc = e
                await asyncio.sleep(0.4 * (attempt + 1))
                continue
            if resp.status_code == 429:
                if attempt < self.max_retries:
                    retry_after = float(resp.headers.get('Retry-After', 1.0))
                    await asyncio.sleep(retry_after)
                    continue
                raise ZypodRateLimitError(429, 'Too Many Requests', _safe_json(resp))
            if resp.status_code in (401, 403):
                raise ZypodAuthError(f'احراز هویت ناموفق ({resp.status_code})')
            if resp.status_code >= 500 and attempt < self.max_retries:
                await asyncio.sleep(0.5 * (attempt + 1))
                continue
            if resp.status_code >= 400:
                raise ZypodAPIError(resp.status_code, resp.text[:500], _safe_json(resp))
            if raw:
                return resp
            return _safe_json(resp)
        raise ZypodError(f'درخواست پس از {self.max_retries + 1} تلاش ناموفق ماند: {last_exc}')

    async def call(self, method: str, path: str, **kw) -> Any:
        return await self._request(method.upper(), path, **kw)

    async def handshake(self) -> str:
        data = await self._request('POST', '/api/Device/Handshake', json=self._device.as_handshake_body())
        key_id = _dig(data, 'keyId') or _dig(data, 'result', 'keyId')
        if not key_id:
            raise ZypodError(f'keyId در پاسخ handshake یافت نشد: {data}')
        self.session.key_id = key_id
        return key_id

    async def request_otp(self, mobile_number: str, referrer: Optional[str]=None) -> Any:
        if not self.session.key_id:
            await self.handshake()
        body = {'mobileNumber': mobile_number, 'keyId': self.session.key_id}
        if referrer:
            body['referrer'] = referrer
        return await self._request('POST', '/api/Account/RequestOtp', json=body)

    async def verify_otp(self, verification_code: str, mobile_number: str='') -> Any:
        body = {'verificationCode': verification_code, 'keyId': self.session.key_id, 'mobileNumber': mobile_number}
        data = await self._request('POST', '/api/Account/VerifyOtp', json=body)
        self._store_tokens(data)
        return data

    async def refresh_token(self) -> Any:
        body = {'refreshToken': self.session.refresh_token, 'keyId': self.session.key_id}
        data = await self._request('POST', '/api/Account/RefreshToken', json=body)
        self._store_tokens(data)
        return data

    async def revoke_token(self) -> Any:
        body = {'refreshToken': self.session.refresh_token}
        return await self._request('POST', '/api/Account/RevokeToken', json=body)

    def set_access_token(self, token: str, refresh: Optional[str]=None) -> None:
        self.session.access_token = token
        if refresh:
            self.session.refresh_token = refresh

    def _store_tokens(self, data: Any) -> None:
        for k in ('accessToken', 'access_token', 'token'):
            v = _dig(data, k) or _dig(data, 'result', k)
            if v:
                self.session.access_token = v
                break
        for k in ('refreshToken', 'refresh_token'):
            v = _dig(data, k) or _dig(data, 'result', k)
            if v:
                self.session.refresh_token = v
                break

    @staticmethod
    async def gather(*coros):
        return await asyncio.gather(*coros)

def _safe_json(resp: httpx.Response) -> Any:
    try:
        return resp.json()
    except Exception:
        return resp.text

def _dig(data: Any, *keys) -> Any:
    cur = data
    for k in keys:
        if isinstance(cur, dict) and k in cur:
            cur = cur[k]
        else:
            return None
    return cur
