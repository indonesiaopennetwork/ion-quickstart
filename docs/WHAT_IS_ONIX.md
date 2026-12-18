# What is ONIX?

ONIX is the adapter that sits between your app and the ION network. Your app never
signs or checks ION messages itself. ONIX does.

```
your app  <-- plain web calls -->  ONIX  <-- signed messages -->  the network
```

## What it does for you

| Direction | ONIX does |
|---|---|
| Your app sends | Checks the message format, signs it with your key, finds the other side in the registry, delivers it |
| Your app receives | Looks up the sender's key in the registry, checks the signature, checks the format, passes it to your app |

## In this kit

- Two ONIX adapters run: one for the buyer side (port 8081), one for the seller side (port 8082).
- Your app sends to `/bap/caller/<action>` (buyer) or `/bpp/caller/<action>` (seller).
- ONIX delivers to the address in `BUYER_APP_URL` or `SELLER_APP_URL`.
- Its settings are generated into `.generated/config/` from `templates/`. Do not edit the generated files.

## What stays the same when you go live

The same ONIX adapter, the same config files. Only these values change:

- Your subscriber ID, key ID and keys
- The public address other participants use to reach you
- The network ID, for production
