# Blobs (images, videos) live on the account's own PDS. Falls back to bsky.social
# when no custom PDS is configured.
def blob_url(did, cid, pds):
    base = (pds or "https://bsky.social").rstrip("/")
    return "%s/xrpc/com.atproto.sync.getBlob?did=%s&cid=%s" % (base, did, cid)
