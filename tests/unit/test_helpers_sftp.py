import asyncio
import stat
from types import SimpleNamespace

from resources import test_helpers_sftp


def test_wait_for_files_polls_until_a_regular_file(monkeypatch):
    class FakeSftpClient:
        calls = 0
        closed = False

        def listdir_attr(self, directory):
            self.calls += 1
            if self.calls == 1:
                return []
            return [
                SimpleNamespace(filename="subfolder", st_mode=stat.S_IFDIR),
                SimpleNamespace(filename="result.dat", st_mode=stat.S_IFREG),
            ]

        def close(self):
            self.closed = True

    class FakeSshClient:
        def __init__(self):
            self.sftp_client = FakeSftpClient()
            self.closed = False

        def load_system_host_keys(self):
            pass

        def set_missing_host_key_policy(self, policy):
            assert isinstance(policy, test_helpers_sftp.paramiko.RejectPolicy)

        def connect(self, **kwargs):
            assert kwargs["hostname"] == "sftp.example.test"
            assert kwargs["username"] == "user"
            assert kwargs["password"] == "secret"

        def open_sftp(self):
            return self.sftp_client

        def close(self):
            self.closed = True

    ssh_client = FakeSshClient()
    monkeypatch.setattr(
        test_helpers_sftp.paramiko, "SSHClient", lambda: ssh_client
    )

    files = test_helpers_sftp._wait_for_files(
        "sftp.example.test", 22, "user", "secret", "/incoming", 1, 0.001
    )

    assert files == ["result.dat"]
    assert ssh_client.sftp_client.calls == 2
    assert ssh_client.sftp_client.closed
    assert ssh_client.closed


def test_keyword_resolves_application_directory_from_config(monkeypatch):
    calls = []

    def fake_wait_for_files(*args):
        calls.append(args)
        return ["result.dat"]

    monkeypatch.setattr(test_helpers_sftp, "_wait_for_files", fake_wait_for_files)

    files = asyncio.run(
        test_helpers_sftp.check_sftp_folder_contains_files(
            "PAYMENT-FILE", "test", timeout=5, poll_interval=0.5
        )
    )

    assert files == ["result.dat"]
    assert calls[0][0:2] == (
        "sftpgo.svevrsclsd001.everesst.kubeport.cegeka.com",
        22,
    )
    assert calls[0][4:] == ("/incoming/payments", 5, 0.5)
