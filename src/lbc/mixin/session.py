import base64
import json
import random
import secrets
import uuid

from curl_cffi import BrowserTypeLiteral, requests

from ..model import Proxy


class SessionMixin:
    def __init__(
        self,
        proxy: Proxy | None = None,
        impersonate: BrowserTypeLiteral = None,
        request_verify: bool = True,
        timeout: int = 30,
        **kwargs,
    ):
        self.session = self._init_session(
            proxy=proxy,
            impersonate=impersonate,
            request_verify=request_verify,
            timeout=timeout,
        )
        self._proxy = proxy
        self._impersonate = impersonate
        super().__init__(**kwargs)

    def _generate_user_agent(self) -> str:
        # LBC;iOS;26.2;iPhone;phone;01234567-89AB-CDEF-0123-456789ABCDEF;wifi;101.44.0;0
        # LBC;Android;11;Android SDK built for arm64;phone;0123456789ABCDEF;wifi;100.85.2;0
        # LBC;<OS>;<OS_VERSION>;<MODEL>;phone;<DEVICE_ID>;wifi;<APP_VERSION>;0
        os = random.choice(["iOS", "Android"])

        if os == "iOS":
            os_version = random.choice(
                [
                    "18.7.12",
                    "26.6.1",
                    "26.6.2",
                    "26.7.2",
                    "26.7.3",
                    "27.0",
                    "27.0.1",
                    "27.1",
                    "27.2",
                    "27.2.1",
                ]
            )

            model = "iPhone"
            device_id = str(uuid.uuid4())

            app_version = random.choice(
                [
                    "101.93.0",
                    "101.92.1",
                    "101.92.0",
                    "101.91.0",
                    "101.90.0",
                    "101.89.0",
                    "101.88.0",
                    "101.87.0",
                    "101.86.0",
                    "101.85.1",
                ]
            )

        else:
            os_version = random.choice(
                [
                    "12",
                    "13",
                    "14",
                    "15",
                    "16",
                    "17",
                ]
            )

            model = random.choice(
                [
                    "SM-G991B",
                    "SM-G996B",
                    "SM-G998B",
                    "SM-S911B",
                    "SM-S916B",
                    "SM-S918B",
                    "SM-A546B",
                    "SM-A137F",
                    "SM-M336B",
                    "Pixel 5",
                    "Pixel 6",
                    "Pixel 6a",
                    "Pixel 7",
                    "Pixel 7 Pro",
                    "Pixel 8",
                    "Pixel 8 Pro",
                    "Mi 10",
                    "Mi 11",
                    "Mi 11 Lite",
                    "Redmi Note 10",
                    "Redmi Note 11",
                    "Redmi Note 12",
                    "POCO F3",
                    "POCO F4",
                    "POCO X3 Pro",
                    "OnePlus 8",
                    "OnePlus 9",
                    "OnePlus 10 Pro",
                    "OnePlus Nord",
                ]
            )

            device_id = uuid.uuid4().hex[:16]

            app_version = random.choice(
                [
                    "100.136.0",
                    "100.135.0",
                    "100.134.2",
                    "100.133.1",
                    "100.132.0",
                    "100.131.1",
                ]
            )
            return (
                f"LBC;{os};{os_version};{model};phone;{device_id};wifi;{app_version};0"
            )

    def _generate_x_lbc_experiment(self) -> str:
        payload = {
            "experiment_visitor_id": secrets.token_hex(32),
            "experiment_user_id": secrets.token_hex(32),
            "rollout_user_id": secrets.token_hex(16),
            "version": 2,
            "rollout_visitor_id": str(uuid.uuid4()).upper(),
        }

        data = json.dumps(payload, separators=(",", ":")).encode("utf-8")
        return base64.b64encode(data).decode("ascii")

    def _init_session(
        self,
        proxy: Proxy | None = None,
        impersonate: BrowserTypeLiteral = None,
        request_verify: bool = True,
        timeout: int = 30,
    ) -> requests.Session:
        """
        Initializes an HTTP session with optional proxy configuration and browser impersonation.

        If no `impersonate` value is provided, a random browser type will be selected among common options.

        Args:
            proxy (Optional[Proxy], optional): Proxy configuration to use for the session. If provided, it will be applied to both HTTP and HTTPS traffic. Defaults to None.
            impersonate (BrowserTypeLiteral, optional): Browser type to impersonate for requests (e.g., "firefox", "chrome", "edge", "safari", "safari_ios", "chrome_android"). If None, a random browser type will be chosen.
            request_verify (bool, optional): Whether to verify SSL certificates for HTTPS requests. Defaults to True.

        Returns:
            requests.Session: A configured session instance ready to send requests.
        """
        if impersonate is None:  # Pick a random browser client
            impersonate = random.choice(
                [
                    "chrome99_android",
                    "safari153",
                    "safari155",
                    "safari170",
                    "safari172_ios",
                    "safari180",
                    "safari180_ios",
                    "safari184",
                    "safari184_ios",
                    "safari260",
                    "safari2601",
                    "safari260_ios",
                    "safari270",
                    "safari270_ios",
                    "firefox133",
                    "firefox135",
                    "firefox144",
                    "firefox147",
                    "firefox153",
                    "firefox154",
                    "firefox155",
                    "firefox160",
                    "tor145",
                    "safari",
                    "safari_ios",
                    "safari_beta",
                    "safari_ios_beta",
                    "firefox",
                    "safari15_3",
                    "safari15_5",
                    "safari17_0",
                    "safari17_2_ios",
                    "safari18_0",
                    "safari18_0_ios",
                ]
            )

        session = requests.Session(impersonate=impersonate, timeout=timeout)

        session.headers.update(
            {
                "User-Agent": self._generate_user_agent(),
                "x-lbc-experiment": self._generate_x_lbc_experiment(),
                "Sec-Fetch-Dest": "empty",
                "Sec-Fetch-Mode": "cors",
                "Sec-Fetch-Site": "same-site",
            }
        )
        if proxy:
            session.proxies = {"http": proxy.url, "https": proxy.url}

        session.get("https://www.leboncoin.fr/", verify=request_verify)  # Init cookies
        return session

    @property
    def proxy(self) -> Proxy:
        return self._proxy

    @proxy.setter
    def proxy(self, value: Proxy):
        if value:
            if isinstance(value, Proxy):
                self.session.proxies = {"http": value.url, "https": value.url}
            else:
                raise TypeError("Proxy must be an instance of the lbc.Proxy")
        else:
            self.session.proxies = {}
        self._proxy = value
