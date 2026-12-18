# Moving from the kit to your own setup

Change one thing at a time. After each step, run the same order again
(`./ion buyer all`, or `./ion buyer select` for a seller).

**Unverified:** steps 3 to 5 have not been run end to end. The registry and
conformance details below must be confirmed with the ION team before you rely on them.

## 1. Plug in your app
Set `BUYER_APP_URL` or `SELLER_APP_URL` in `settings.env`, then `./ion start`.
See [BUYER.md](BUYER.md) or [SELLER.md](SELLER.md).

## 2. Use your own test identity
You need a subscriber ID, key ID and signing keys registered for `ion.id/testnet`.
Get them from the ION developer portal (devlabs). Copy `settings.local.env.example`
to `settings.local.env` and fill in all four values for your side
(`BAP_*` for buyer, `BPP_*` for seller). Run `./ion start`, then the same order.
Never use production keys here.

## 3. Run ONIX on your own server
Copy `templates/` and `compose.yaml` to your server. Fill the `{{...}}` values in the
templates with your own: subscriber ID, key ID, keys, app URL, network ID.
Your server needs:

- A public HTTPS address that reaches the receiver paths (`/bap/receiver/` or `/bpp/receiver/`)
- The caller paths **not** reachable from outside
- Outbound internet for registry and schema lookups

## 4. Register your public address
Your registry entry must carry that public address, including the receiver path.
Ask the ION team how entries are created and changed.

## 5. Trade with a real participant
Replace the stand-in with another testnet participant. Complete an order between you.

## 6. Conformance and production
Run the applicable ION conformance tests, then register for production with
production keys. Ask the ION team which tests apply. This kit does not run them.
