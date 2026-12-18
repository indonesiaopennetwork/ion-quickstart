# When something fails

1. Run `./ion check`.
2. Read the adapter logs: `./ion logs onix-bap onix-bpp`, or open port 8080.
3. Still stuck: `./ion reset`, then `./ion start`.

| You see | Likely cause |
|---|---|
| `Cannot reach http://localhost:8081` | The kit is not running: `./ion start` |
| `ONIX refused it` | Read the message shown: signature, registry or message format |
| `no on_select within 30s` | The seller side did not reply |
| Your app gets nothing | It listens on `127.0.0.1` only, or the URL in `settings.env` is wrong |
