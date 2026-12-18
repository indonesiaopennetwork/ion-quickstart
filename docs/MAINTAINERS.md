# For maintainers

## Where this came from

`templates/` and `postman/` are copied from
`indonesiaopennetwork/ion-onix` at `7c5aafa402a56684012e7fa94251884688b3b7e2`, folder `testnet/`.

Changes made here:

- App addresses became `BUYER_APP_URL` and `SELLER_APP_URL`.
- The sample buyer app was replaced by `app/inbox.py`, so replies can be shown.
- Config is generated into `.generated/`; templates are never edited in place.
- ngrok and `discover` were left out. Adapters reach each other through `reverse-proxy`.
- Keys are not stored here. They are downloaded from the commit above, pinned in `ion`.

## Before sharing with developers

- [ ] The `smoke` workflow is green.
- [ ] `./ion buyer all` works in a fresh codespace.
- [ ] Two developers who have not seen the kit can do it without help.
- [ ] Pin the `latest` images in `compose.yaml` to the versions that passed.
