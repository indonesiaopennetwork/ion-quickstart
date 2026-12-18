# Buyer guide

You send requests. The seller replies. Here a stand-in seller replies for you.

```
your app -> ONIX (port 8081) -> seller
your app <- ONIX             <- seller
```

## 1. See an order work

```sh
./ion buyer all
```

It sends `select`, `init`, `confirm` and `status`, and shows each `on_...` reply.
Open the files it names to read the full messages.

## 2. Try each step

```sh
./ion buyer                 # lists every step
./ion buyer select
./ion buyer cancel
```

## 3. Plug in your app

Run your app in this codespace, listening on `0.0.0.0`.

1. In `settings.env` set `BUYER_APP_URL=http://host.docker.internal:5000/callbacks`
   (your port and path), then run `./ion start`.
2. Your app sends each request to `http://localhost:8081/bap/caller/<action>`.
3. Your app receives `POST <BUYER_APP_URL>/on_<action>` and replies:

```json
{ "message": { "ack": { "status": "ACK" } } }
```

In every request's `context` use `bapUri` `http://reverse-proxy:9000/bap/receiver`,
`bppUri` `http://reverse-proxy:9000/bpp/receiver` and the testnet subscriber IDs.
Copy message bodies from `.generated/inbox/` and `postman/`.
