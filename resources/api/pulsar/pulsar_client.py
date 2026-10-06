import logging
from pathlib import Path
from typing import Optional
from pulsar import Client, AuthenticationTLS

logger = logging.getLogger(__name__)
BASE = Path(__file__).parent
PULSAR_URL = "pulsar+ssl://pulsar-tst02-sni.everesst.cegeka.com:443"

class PulsarClient:
    def __init__(self):
        self._allow_log:bool = False
        self._client:Optional[Client] = None
        self.since_ms:Optional[int] = None  # publish-time (epoch ms) readers seek to; None = read from earliest

    def set_logging(self, allowed:bool):
        """ This function will set the logging"""
        self._allow_log = allowed

    @property
    def client(self) -> Client:
        """Return the underlying Pulsar Client, raising if not open."""
        if self._client is None:
            raise RuntimeError("PulsarClient is not open. Call open() first.")
        return self._client

    @property
    def is_open(self) -> bool:
        """Return True if the client connection is currently open."""
        return self._client is not None

    def open(self):
        """
        This function will open a connection to the Pulsar server
        """
        auth = AuthenticationTLS(
            str(BASE / "my-role.cert.pem"),
            str(BASE / "my-role.key-pk8.pem")
        )
        common_kwargs = dict(
            tls_trust_certs_file_path=str(BASE / "ca.cert_full.pem"),
            tls_allow_insecure_connection=False,
            authentication=auth,
        )
        pulsar_logger = logging.getLogger("pulsar")
        if self._allow_log:
            pulsar_logger.setLevel(logging.WARNING)
            self._client = Client(
                PULSAR_URL,
                logger=pulsar_logger,
                **common_kwargs,
            )
        else:
            self._client = Client(PULSAR_URL, **common_kwargs)

    def subscribe(self, topic, subscription_name, **kwargs):
        """Subscribe using the underlying Pulsar client."""
        return self.client.subscribe(topic=topic, subscription_name=subscription_name, **kwargs)

    def reader(self, full_topic, **kwargs):
        """Rerurn a reader objec using the underlying Pulsar client"""
        return self.client.create_reader(full_topic, **kwargs)

    def close(self):
        """Close the Pulsar client connection."""
        if self._client is None:
            logger.warning("PulsarClient is already closed or was never opened.")
            return
        self._client.close()
        self._client = None
        logger.info("PulsarClient closed.")
