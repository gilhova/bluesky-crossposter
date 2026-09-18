import unittest
from main.pds import blob_url

DID = "did:plc:abc123"
CID = "bafkreiexample"


class BlobUrlTest(unittest.TestCase):
    def test_uses_configured_pds(self):
        self.assertEqual(
            blob_url(DID, CID, "https://northsky.social"),
            "https://northsky.social/xrpc/com.atproto.sync.getBlob?did=did:plc:abc123&cid=bafkreiexample",
        )

    def test_ignores_trailing_slash_on_pds(self):
        self.assertEqual(
            blob_url(DID, CID, "https://northsky.social/"),
            "https://northsky.social/xrpc/com.atproto.sync.getBlob?did=did:plc:abc123&cid=bafkreiexample",
        )

    def test_falls_back_to_bsky_social_when_no_pds_configured(self):
        self.assertEqual(
            blob_url(DID, CID, None),
            "https://bsky.social/xrpc/com.atproto.sync.getBlob?did=did:plc:abc123&cid=bafkreiexample",
        )


if __name__ == "__main__":
    unittest.main()
